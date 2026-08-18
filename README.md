# United Digital Impact — Meta OAuth Callback

This tiny Render service exists only because Meta requires an HTTPS OAuth redirect. It does **not** store access tokens, App Secrets, analytics data, or user data. It receives Meta's short-lived authorization response and sends the browser back to the United Digital Impact app running on your Mac at `http://127.0.0.1:8765/meta/callback`.

## Deploy on Render

1. Put the files in this folder into a small GitHub repository, for example `united-digital-meta-callback`.
2. In Render choose **New → Web Service** and connect that repository.
3. Build command: `pip install -r requirements.txt`
4. Start command: `gunicorn app:app`
5. Deploy. No environment variables, database, disk, App Secret, or API keys are required.
6. Open the generated `https://...onrender.com/` URL. You should see JSON with `"status": "ok"`.
7. Your Meta redirect URI is the Render URL plus `/meta/callback`, for example `https://united-digital-meta-callback.onrender.com/meta/callback`.
8. Add that exact HTTPS URI in Meta under **Facebook Login for Business → Settings → Valid OAuth Redirect URIs**.
9. Paste the same exact URI into the **Meta HTTPS Callback URL** field in the updated United Digital Impact dashboard and click **Save Callback URL**.
10. Click **Connect / Reconnect Meta**.

The local dashboard uses the same Render HTTPS URI during Meta's token exchange, which is required for OAuth redirect matching.
