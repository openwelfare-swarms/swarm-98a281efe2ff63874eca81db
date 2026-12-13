import re


def to_snake_case(name: str) -> str:
    """Convert camelCase, PascalCase, kebab-case or spaced words to snake_case.

    >>> to_snake_case("helloWorld")
    'hello_world'
    >>> to_snake_case("HTTPServerError")
    'http_server_error'
    >>> to_snake_case("kebab-case name")
    'kebab_case_name'
    >>> to_snake_case("")
    ''
    """
    words = re.findall(r"[A-Z]+(?=[A-Z][a-z]|\d|\b|_)|[A-Z]?[a-z]+|[A-Z]+|\d+", name)
    return "_".join(w.lower() for w in words)
