def is_valid_url(url):
    # 1) Must be a string like input
    url = url.strip()

    # 2) No spaces allowed
    if " " in url:
        return False

    # 3) Must start with http:// or https://
    if url.startswith("http://"):
        rest = url[len("http://"):]
    elif url.startswith("https://"):
        rest = url[len("https://"):]
    else:
        return False

    # 4) Must have something after the protocol
    if rest == "":
        return False

    # 5) Remove path/query by cutting at first "/"
    slash_pos = rest.find("/")
    if slash_pos != -1:
        domain = rest[:slash_pos]
    else:
        domain = rest

    # 6) Domain must contain at least one dot
    if "." not in domain:
        return False

    # 7) Domain can't start/end with dot
    if domain.startswith(".") or domain.endswith("."):
        return False

    # 8) No empty parts (avoid google..com)
    parts = domain.split(".")
    for p in parts:
        if p == "":
            return False

    # 9) Last part (TLD) should be at least 2 characters (com, uk, es)
    if len(parts[-1]) < 2:
        return False

    return True
