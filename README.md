# مكتبة mocksftp للغة APL

مكتبة mocksftp للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `mocksftp`.

## التثبيت

```
عمار مكتبة تحميل mocksftp
```

أو من داخل مشروعك:

```apl
استورد mocksftp
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `mocksftp`، فلازم تكون متسطبة:

```
pip install mocksftp
```

## الكلمات اللي بتضيفها

**28 عنصراً عربياً** (الدوال: 26، الثوابت: 2).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `موكسفتب_ديكوراتورس_ريتورنس_سفتب_خطأ` | `mocksftp.decorators.returns_sftp_error` | دالة |
| `موكسفتب_سيرفير_سيرفير` | `mocksftp.server.Server` | دالة |
| `موكسفتب_سيرفير_سيرفير_أضف_وسير` | `mocksftp.server.Server.add_user` | دالة |
| `موكسفتب_سيرفير_سيرفير_إيقاف` | `mocksftp.server.Server.stop` | دالة |
| `موكسفتب_سيرفير_سيرفير_بدء` | `mocksftp.server.Server.start` | دالة |
| `موكسفتب_سيرفير_سيرفير_كلينت` | `mocksftp.server.Server.client` | دالة |
| `موكسفتب_سيرفير_هاندلير` | `mocksftp.server.Handler` | دالة |
| `موكسفتب_سيرفير_هاندلير_تشيك_اوث_بوبليكي` | `mocksftp.server.Handler.check_auth_publickey` | دالة |
| `موكسفتب_سيرفير_هاندلير_تشيك_تشانيل_ريكويست` | `mocksftp.server.Handler.check_channel_request` | دالة |
| `موكسفتب_سيرفير_هاندلير_جلب_الويد_اوثس` | `mocksftp.server.Handler.get_allowed_auths` | دالة |
| `موكسفتب_ينتيرفاك_SFTP_سيرفير_ينتيرفاك` | `mocksftp.interface.SFTPServerInterface` | دالة |
| `موكسفتب_ينتيرفاك_SFTP_سيرفير_ينتيرفاك_احذف` | `mocksftp.interface.SFTPServerInterface.remove` | دالة |
| `موكسفتب_ينتيرفاك_SFTP_سيرفير_ينتيرفاك_افتح` | `mocksftp.interface.SFTPServerInterface.open` | دالة |
| `موكسفتب_ينتيرفاك_SFTP_سيرفير_ينتيرفاك_بوسيكس_رينام` | `mocksftp.interface.SFTPServerInterface.posix_rename` | دالة |
| `موكسفتب_ينتيرفاك_SFTP_سيرفير_ينتيرفاك_تشاتر` | `mocksftp.interface.SFTPServerInterface.chattr` | دالة |
| `موكسفتب_ينتيرفاك_SFTP_سيرفير_ينتيرفاك_حالة` | `mocksftp.interface.SFTPServerInterface.stat` | دالة |
| `موكسفتب_ينتيرفاك_SFTP_سيرفير_ينتيرفاك_رمدير` | `mocksftp.interface.SFTPServerInterface.rmdir` | دالة |
| `موكسفتب_ينتيرفاك_SFTP_سيرفير_ينتيرفاك_ريدلينك` | `mocksftp.interface.SFTPServerInterface.readlink` | دالة |
| `موكسفتب_ينتيرفاك_SFTP_سيرفير_ينتيرفاك_رينام` | `mocksftp.interface.SFTPServerInterface.rename` | دالة |
| `موكسفتب_ينتيرفاك_SFTP_سيرفير_ينتيرفاك_سيسيون_ستارتيد` | `mocksftp.interface.SFTPServerInterface.session_started` | دالة |
| `موكسفتب_ينتيرفاك_SFTP_سيرفير_ينتيرفاك_سيسيون_ينديد` | `mocksftp.interface.SFTPServerInterface.session_ended` | دالة |
| `موكسفتب_ينتيرفاك_SFTP_سيرفير_ينتيرفاك_سيملينك` | `mocksftp.interface.SFTPServerInterface.symlink` | دالة |
| `موكسفتب_ينتيرفاك_SFTP_سيرفير_ينتيرفاك_قائمة_فولدير` | `mocksftp.interface.SFTPServerInterface.list_folder` | دالة |
| `موكسفتب_ينتيرفاك_SFTP_سيرفير_ينتيرفاك_لستات` | `mocksftp.interface.SFTPServerInterface.lstat` | دالة |
| `موكسفتب_ينتيرفاك_SFTP_سيرفير_ينتيرفاك_مكدير` | `mocksftp.interface.SFTPServerInterface.mkdir` | دالة |
| `موكسفتب_ينتيرفاك_SFTP_هاندل` | `mocksftp.interface.SFTPHandle` | دالة |
| `موكسفتب_مفاتيح_سيرفير_بريفات_KEY` | `mocksftp.keys.SERVER_PRIVATE_KEY` | ثابت |
| `موكسفتب_مفاتيح_عينة_USER_بريفات_KEY` | `mocksftp.keys.SAMPLE_USER_PRIVATE_KEY` | ثابت |
