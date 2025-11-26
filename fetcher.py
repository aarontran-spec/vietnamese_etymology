import requests
from bs4 import BeautifulSoup

headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/117.0.0.0 Safari/537.36"
}

def fetch_reference(word):
    """
    Fetches the Wiktionary page for a given Vietnamese word
    and returns the 'Etymology' subsection text if it exists.
    If no formal Etymology heading exists, returns all Vietnamese content.
    Skips other language sections.
    """
    url = f"https://en.wiktionary.org/wiki/{word}"
    
    response = requests.get(url, headers=headers)
    if response.status_code != 200:
        return f"Error fetching page: {response.status_code}"

    soup = BeautifulSoup(response.text, "html.parser")

    vietnamese_section = None
    for h2 in soup.find_all("h2"):
        lang_span = h2.find("span", class_="mw-headline")
        if (lang_span and lang_span.text.strip().lower() == "vietnamese") or \
           (h2.get("id") and h2["id"].strip().lower() == "vietnamese"):
            vietnamese_section = h2
            break

    if not vietnamese_section:
        return "No Vietnamese section found on this page."

    etymology_content = []
    for tag in vietnamese_section.find_all_next():
        # Stop if we reach another language section
        if tag.name == "h2":
            break

        if tag.name == "h3":
            sub_span = tag.find("span", class_="mw-headline")
            sub_text = (sub_span.text.strip().lower() if sub_span else tag.get("id", "").strip().lower())
            if not sub_text:
                sub_text = tag.get_text(strip=True).lower()
            if "etymology" in sub_text:
                for et_sibling in tag.find_all_next():
                    if et_sibling.name in ["h2", "h3"]:
                        break
                    etymology_content.append(et_sibling.get_text(separator="\n", strip=True))
                break

    if not etymology_content:
        fallback_content = []
        for sibling in vietnamese_section.find_all_next():
            if sibling.name == "h2":
                break
            fallback_content.append(sibling.get_text(separator="\n", strip=True))
        etymology_content = fallback_content

    return "\n".join([line for line in etymology_content if line.strip()])