from flask import Flask, request, Response
from html import escape
from urllib.parse import urlencode

app = Flask(__name__)
LOCAL_CALLBACK = "http://127.0.0.1:8765/meta/callback"

@app.after_request
def secure_headers(resp):
    resp.headers['Cache-Control'] = 'no-store, no-cache, must-revalidate, max-age=0'
    resp.headers['Pragma'] = 'no-cache'
    resp.headers['Referrer-Policy'] = 'no-referrer'
    resp.headers['X-Content-Type-Options'] = 'nosniff'
    resp.headers['X-Frame-Options'] = 'DENY'
    return resp

@app.get('/')
def health():
    return {
        'service': 'United Digital Impact Meta OAuth Callback',
        'status': 'ok',
        'stores_data': False
    }

@app.get('/meta/callback')
def meta_callback():
    allowed = ['code', 'state', 'error', 'error_reason', 'error_description']
    params = {k: request.args.get(k) for k in allowed if request.args.get(k) is not None}
    local_url = LOCAL_CALLBACK + ('?' + urlencode(params) if params else '')
    safe_url = escape(local_url, quote=True)
    body = f"""<!doctype html>
<html><head><meta charset='utf-8'><meta name='viewport' content='width=device-width,initial-scale=1'>
<meta http-equiv='refresh' content='1;url={safe_url}'>
<title>Returning to United Digital Impact</title>
<style>body{{font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',sans-serif;background:#f5f7f9;color:#17212b;margin:0}}main{{max-width:680px;margin:14vh auto;background:white;padding:32px;border-radius:16px;box-shadow:0 10px 30px rgba(0,0,0,.08)}}a{{display:inline-block;margin-top:14px;padding:11px 16px;border-radius:9px;background:#17212b;color:white;text-decoration:none}}small{{color:#65717d}}</style>
</head><body><main><h2>Meta authorization received</h2>
<p>Returning securely to United Digital Impact on this Mac.</p>
<a href='{safe_url}'>Return to dashboard</a>
<p><small>This callback service does not store your authorization code, access token, App Secret, or analytics data.</small></p>
</main></body></html>"""
    return Response(body, mimetype='text/html')
