"""مولّد تلقائياً — مكتبة h2o_authn لـ APL.

مكتبة h2o_authn للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية h2o_authn، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

H2O_AUTHN_FUNCS = {
    "ه_2_و_اوثن_بروفيدير_اسينك_توكين_بروفيدير": "h2o_authn.provider.AsyncTokenProvider",
    "ه_2_و_اوثن_بروفيدير_اسينك_توكين_بروفيدير_اس_تزامن": "h2o_authn.provider.AsyncTokenProvider.as_sync",
    "ه_2_و_اوثن_بروفيدير_اسينك_توكين_بروفيدير_توكين": "h2o_authn.provider.AsyncTokenProvider.token",
    "ه_2_و_اوثن_بروفيدير_اسينك_توكين_بروفيدير_ويث_سكوب": "h2o_authn.provider.AsyncTokenProvider.with_scope",
    "ه_2_و_اوثن_بروفيدير_توكين_بروفيدير": "h2o_authn.provider.TokenProvider",
    "ه_2_و_اوثن_بروفيدير_توكين_بروفيدير_اس_اسينك": "h2o_authn.provider.TokenProvider.as_async",
    "ه_2_و_اوثن_بروفيدير_توكين_بروفيدير_توكين": "h2o_authn.provider.TokenProvider.token",
    "ه_2_و_اوثن_بروفيدير_توكين_بروفيدير_ويث_سكوب": "h2o_authn.provider.TokenProvider.with_scope",
    "ه_2_و_اوثن_توكين_توكين": "h2o_authn.token.Token",
    "ه_2_و_اوثن_توكين_كونتينير": "h2o_authn.token.Container",
    "ه_2_و_اوثن_توكين_كونتينير_حدّث_توكين": "h2o_authn.token.Container.update_token",
    "ه_2_و_اوثن_توكين_كونتينير_ريفريش_ريكويريد": "h2o_authn.token.Container.refresh_required",
    "ه_2_و_اوثن_خطأ_أساس_خطأ": "h2o_authn.error.BaseError",
    "ه_2_و_اوثن_خطأ_توكين_يندبوينت_خطأ": "h2o_authn.error.TokenEndpointError",
}

H2O_AUTHN_CONSTS = {
    "ه_2_و_اوثن_بروفيدير_TOKEN_يندبوينت_URL_ENV": "h2o_authn.provider.TOKEN_ENDPOINT_URL_ENV",
}

IMPORT_MODULES = ['h2o_authn', 'h2o_authn.error', 'h2o_authn.provider', 'h2o_authn.token']
IMPORT_CHECK = r"(?<![\w.])(?:h2o_authn)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

H2O_AUTHN_HELP = [
    "# h2o_authn - مكتبة h2o_authn للغة APL",
]

_H2O_AUTHN_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _h2o_authn_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in H2O_AUTHN_CONSTS:
        return H2O_AUTHN_CONSTS[word]
    if word in H2O_AUTHN_FUNCS:
        return H2O_AUTHN_FUNCS[word] + (open_paren or "")
    return match.group(0)


def H2O_AUTHN_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _H2O_AUTHN_TOKEN.sub(_h2o_authn_replace, text)
