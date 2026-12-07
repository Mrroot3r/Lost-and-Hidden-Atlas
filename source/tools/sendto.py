"""Where the Atlas sends things that do not go through the Google Form.

PHOTO_TO is the address of the photo receiver, a Google Apps Script web app in the owner's Google account
(source/receiver/photos.gs; GUIDE.md section 15, "Photos people send"). The build puts it in the place data (make.py, `pto`), so the
app and the website both get a new address with the next data update, with no new app. Empty: "Add your photo" is not shown.
Only the owner gives this address, in the maintainer's chat. It is not a secret: anyone can send a photo to it, which is its job.
Test: tools/make_test.py.
"""
import re
PHOTO_TO = 'https://script.google.com/macros/s/AKfycbzcx_lJ_zON5SqE6OIhoLhZj07scjGlWLLgLHxzzLYoOKJGqFTk-OsrhAAKWRSGFtQtZA/exec'      # given by the owner in the maintainer's chat, December 7, 2026

def photo_to(v=None):
    """The address as the build may use it: '' when none is set, and the build stops on anything that is not a Google Apps Script
    web app's address, so a slip of the hand cannot point every reader's photos somewhere else."""
    v = (PHOTO_TO if v is None else v) or ''
    if v and not re.fullmatch(r'https://script\.google\.com/macros/s/[A-Za-z0-9_-]{20,120}/exec', v):
        raise SystemExit('tools/sendto.py: PHOTO_TO is not the address of a Google Apps Script web app (https://script.google.com/macros/s/.../exec)')
    return v
