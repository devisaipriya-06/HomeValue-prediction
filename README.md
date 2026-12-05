# HomeValue AI — Customer Website + Admin Dashboard

A Flask + SQLite starter project for new-home budget planning, existing-property renovation enquiries, multi-image design inspiration, customer accounts and a private admin dashboard.

## Features
- Public customer website with guest browsing (no account required to explore or submit an enquiry).
- Customer register/login, optional Google OAuth sign-in (requires your Google OAuth credentials), and a private **My Enquiries** page for enquiries submitted while logged in.
- New property planning: property type, location, BHK, area and customer-entered total budget.
- Budget allocation across construction materials/work categories, with a description of typical materials and an indicative amount per category.
- Existing property: renovation/redesign request or a cautious property-value enquiry (no invented market valuation).
- Traditional, Modern, Minimalist and Luxury design gallery with multiple images per room category.
- Private admin login, enquiry list and status updates.
- SQLite database created automatically as `homevalue.db`.

## Run on Windows / VS Code
1. Extract the ZIP.
2. Open the extracted `HomeValue_AI` folder in VS Code.
3. Open Terminal → New Terminal.
4. Run:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python app.py
```

5. Open the customer website: `http://127.0.0.1:5000`
6. Admin page: `http://127.0.0.1:5000/admin/login`

## Initial local admin login
- Username: `admin`
- Password: `HomeValue@2026`

Change these before using the website publicly. Set environment variables before starting Flask:

```powershell
$env:ADMIN_USERNAME="your-admin-name"
$env:ADMIN_PASSWORD="your-strong-password"
$env:SECRET_KEY="a-long-random-secret"
python app.py
```

## Contact details currently configured
- Phone: 9632587410
- Email: Priya5182@gmail.com (please verify the spelling before public deployment)
- Address: vjd (please replace with the complete business address)
- Working hours: Monday – Saturday, 9 AM – 6 PM

You can change these through environment variables `BUSINESS_PHONE`, `BUSINESS_EMAIL`, and `BUSINESS_ADDRESS`.

## Important estimate limitations
The budget breakdown is a transparent early-planning allocation using percentage assumptions. It is **not** a verified bill of quantities, material brand recommendation, live market quote or contractor offer. Actual prices depend on local supplier rates, quantities, quality/brand, design drawings, labour, taxes, transport and site conditions. A site visit and local quotations are needed before committing money. The app does not produce an unsupported current market valuation for existing properties; reliable valuation needs verified comparable sales/listings for the exact locality.

Design gallery photos are inspiration references loaded from Unsplash. They are not photographs of a promised completed project and do not imply supplier or contractor affiliation.

## Customer account note
Guest enquiries are saved and their summary is shown immediately. An enquiry submitted as a guest is not automatically attached to a later-created customer account. To have future enquiries listed under **My Enquiries**, log in before submitting them.

## Google sign-in setup (optional)
Email/password works immediately. To enable Google sign-in, create OAuth credentials in Google Cloud Console, add the authorized redirect URI `http://127.0.0.1:5000/login/google/callback`, then set these PowerShell variables before running the app:

```powershell
$env:GOOGLE_CLIENT_ID="your-google-client-id"
$env:GOOGLE_CLIENT_SECRET="your-google-client-secret"
python app.py
```

For a deployed website, use your real HTTPS domain as the authorized redirect URI. Until credentials are configured, the Google button explains that setup is needed and email/password login remains available.
