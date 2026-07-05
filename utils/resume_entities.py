import re


def extract_email(text):

    pattern = r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}"

    match = re.search(pattern, text)

    return match.group() if match else "Not Found"


def extract_phone(text):

    pattern = r"(\+91[\-\s]?)?[6-9]\d{9}"

    match = re.search(pattern, text)

    return match.group() if match else "Not Found"


def extract_github(text):

    pattern = r"github\.com/[A-Za-z0-9_-]+"

    match = re.search(pattern, text)

    return match.group() if match else "Not Found"


def extract_linkedin(text):

    pattern = r"linkedin\.com/in/[A-Za-z0-9_-]+"

    match = re.search(pattern, text)

    return match.group() if match else "Not Found"