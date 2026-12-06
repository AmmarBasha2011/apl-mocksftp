"""مولّد تلقائياً — مكتبة mocksftp لـ APL.

مكتبة mocksftp للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية mocksftp، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MOCKSFTP_FUNCS = {
    "موكسفتب_ديكوراتورس_ريتورنس_سفتب_خطأ": "mocksftp.decorators.returns_sftp_error",
    "موكسفتب_سيرفير_سيرفير": "mocksftp.server.Server",
    "موكسفتب_سيرفير_سيرفير_أضف_وسير": "mocksftp.server.Server.add_user",
    "موكسفتب_سيرفير_سيرفير_إيقاف": "mocksftp.server.Server.stop",
    "موكسفتب_سيرفير_سيرفير_بدء": "mocksftp.server.Server.start",
    "موكسفتب_سيرفير_سيرفير_كلينت": "mocksftp.server.Server.client",
    "موكسفتب_سيرفير_هاندلير": "mocksftp.server.Handler",
    "موكسفتب_سيرفير_هاندلير_تشيك_اوث_بوبليكي": "mocksftp.server.Handler.check_auth_publickey",
    "موكسفتب_سيرفير_هاندلير_تشيك_تشانيل_ريكويست": "mocksftp.server.Handler.check_channel_request",
    "موكسفتب_سيرفير_هاندلير_جلب_الويد_اوثس": "mocksftp.server.Handler.get_allowed_auths",
    "موكسفتب_ينتيرفاك_SFTP_سيرفير_ينتيرفاك": "mocksftp.interface.SFTPServerInterface",
    "موكسفتب_ينتيرفاك_SFTP_سيرفير_ينتيرفاك_احذف": "mocksftp.interface.SFTPServerInterface.remove",
    "موكسفتب_ينتيرفاك_SFTP_سيرفير_ينتيرفاك_افتح": "mocksftp.interface.SFTPServerInterface.open",
    "موكسفتب_ينتيرفاك_SFTP_سيرفير_ينتيرفاك_بوسيكس_رينام": "mocksftp.interface.SFTPServerInterface.posix_rename",
    "موكسفتب_ينتيرفاك_SFTP_سيرفير_ينتيرفاك_تشاتر": "mocksftp.interface.SFTPServerInterface.chattr",
    "موكسفتب_ينتيرفاك_SFTP_سيرفير_ينتيرفاك_حالة": "mocksftp.interface.SFTPServerInterface.stat",
    "موكسفتب_ينتيرفاك_SFTP_سيرفير_ينتيرفاك_رمدير": "mocksftp.interface.SFTPServerInterface.rmdir",
    "موكسفتب_ينتيرفاك_SFTP_سيرفير_ينتيرفاك_ريدلينك": "mocksftp.interface.SFTPServerInterface.readlink",
    "موكسفتب_ينتيرفاك_SFTP_سيرفير_ينتيرفاك_رينام": "mocksftp.interface.SFTPServerInterface.rename",
    "موكسفتب_ينتيرفاك_SFTP_سيرفير_ينتيرفاك_سيسيون_ستارتيد": "mocksftp.interface.SFTPServerInterface.session_started",
    "موكسفتب_ينتيرفاك_SFTP_سيرفير_ينتيرفاك_سيسيون_ينديد": "mocksftp.interface.SFTPServerInterface.session_ended",
    "موكسفتب_ينتيرفاك_SFTP_سيرفير_ينتيرفاك_سيملينك": "mocksftp.interface.SFTPServerInterface.symlink",
    "موكسفتب_ينتيرفاك_SFTP_سيرفير_ينتيرفاك_قائمة_فولدير": "mocksftp.interface.SFTPServerInterface.list_folder",
    "موكسفتب_ينتيرفاك_SFTP_سيرفير_ينتيرفاك_لستات": "mocksftp.interface.SFTPServerInterface.lstat",
    "موكسفتب_ينتيرفاك_SFTP_سيرفير_ينتيرفاك_مكدير": "mocksftp.interface.SFTPServerInterface.mkdir",
    "موكسفتب_ينتيرفاك_SFTP_هاندل": "mocksftp.interface.SFTPHandle",
}

MOCKSFTP_CONSTS = {
    "موكسفتب_مفاتيح_سيرفير_بريفات_KEY": "mocksftp.keys.SERVER_PRIVATE_KEY",
    "موكسفتب_مفاتيح_عينة_USER_بريفات_KEY": "mocksftp.keys.SAMPLE_USER_PRIVATE_KEY",
}

IMPORT_MODULES = ['mocksftp', 'mocksftp.decorators', 'mocksftp.interface', 'mocksftp.keys', 'mocksftp.server']
IMPORT_CHECK = r"(?<![\w.])(?:mocksftp)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MOCKSFTP_HELP = [
    "# mocksftp - مكتبة mocksftp للغة APL",
]

_MOCKSFTP_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _mocksftp_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MOCKSFTP_CONSTS:
        return MOCKSFTP_CONSTS[word]
    if word in MOCKSFTP_FUNCS:
        return MOCKSFTP_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MOCKSFTP_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MOCKSFTP_TOKEN.sub(_mocksftp_replace, text)
