"""مولّد تلقائياً — مكتبة zi_api_auth_client لـ APL.

مكتبة zi_api_auth_client للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية zi_api_auth_client، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ZI_API_AUTH_CLIENT_FUNCS = {
    "زي_ابي_اوث_كلينت_بكي_اوثينتيكاتيون": "zi_api_auth_client.pki_authentication",
    "زي_ابي_اوث_كلينت_زي_ابي_اوث_كلينت_اوث_كلينت": "zi_api_auth_client.zi_api_auth_client.AuthClient",
    "زي_ابي_اوث_كلينت_زي_ابي_اوث_كلينت_اوث_كلينت_بكي_اوثينتيكاتيون": "zi_api_auth_client.zi_api_auth_client.AuthClient.pki_authentication",
    "زي_ابي_اوث_كلينت_زي_ابي_اوث_كلينت_اوث_كلينت_وسير_اسم_بود_اوثينتيكاتيون": "zi_api_auth_client.zi_api_auth_client.AuthClient.user_name_pwd_authentication",
    "زي_ابي_اوث_كلينت_وسير_اسم_بود_اوثينتيكاتيون": "zi_api_auth_client.user_name_pwd_authentication",
}

ZI_API_AUTH_CLIENT_CONSTS = {
}

IMPORT_MODULES = ['zi_api_auth_client', 'zi_api_auth_client.zi_api_auth_client']
IMPORT_CHECK = r"(?<![\w.])(?:zi_api_auth_client)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ZI_API_AUTH_CLIENT_HELP = [
    "# zi_api_auth_client - مكتبة zi_api_auth_client للغة APL",
]

_ZI_API_AUTH_CLIENT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _zi_api_auth_client_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ZI_API_AUTH_CLIENT_CONSTS:
        return ZI_API_AUTH_CLIENT_CONSTS[word]
    if word in ZI_API_AUTH_CLIENT_FUNCS:
        return ZI_API_AUTH_CLIENT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ZI_API_AUTH_CLIENT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ZI_API_AUTH_CLIENT_TOKEN.sub(_zi_api_auth_client_replace, text)
