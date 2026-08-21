# Stripe Setup Guide for Digital Downloads

This guide provides the necessary steps and information for the owner to set up a Stripe account and use Payment Links to sell digital worksheet downloads.

## 1. Stripe Account Setup
Creating a Stripe account is free and usually takes only a few minutes to get started.

### How to Create an Account:
1.  Go to [Stripe.com](https://stripe.com) and click **Start now**.
2.  Enter your email, full name, and create a password.
3.  **Activate your account**: You will need to provide business details to begin accepting payments.

### Information Needed:
*   **Business Structure**: Individual, LLC, or Corporation.
*   **Tax ID**: SSN (for individuals) or EIN (for businesses).
*   **Bank Account**: Routing number and account number for payouts.
*   **Business Address**: A physical address associated with you or your business.
*   **Website URL**: If your store isn't live yet, you can use a social media profile or a placeholder description of what you sell.

### Verification Time:
*   **Initial Approval**: Often instantaneous or within 1 hour.
*   **Full Verification**: Stripe may take **1–2 business days** to review your documents before your first payout.

---

## 2. Stripe Payment Links (No-Code Sales)
Stripe Payment Links are the best option for our static storefront. They allow you to create a "Buy" button without any backend code.

### Creating a Link for Each Product:
1.  In the Stripe Dashboard, go to **Payments** > **Payment Links**.
2.  Click **+ New**.
3.  Select **Products** and add your worksheet (Title, Image, and Price).
4.  **Set Fixed Prices**: You can create separate products for your $7, $10, and $15 packs.
5.  **Note on Freebies**: Stripe Payment Links require a minimum charge of **$0.50**. For our $0 freebie, do **not** use Stripe. Instead, provide a direct download link on the website or use an email sign-up form (like Flodesk).

### Setting up a "Thank You" Redirect:
1.  In the Payment Link creation screen, click the **After payment** tab.
2.  Select **Don't show confirmation page**.
3.  Enter the **Redirect URL** (e.g., your hidden download page or a direct link to the file).

---

## 3. PDF Delivery After Purchase
Since Stripe does not host your PDF files directly, you must host them elsewhere and provide the link.

### Delivery Options:
*   **Method A: Custom Confirmation Page (Simplest)**: Stripe shows a "Thank you" page with a message you write. Include the download link (e.g., Google Drive) in this message.
*   **Method B: URL Redirect (Professional)**: After payment, the customer is immediately sent to a page on your site or a direct file link.
*   **Digital Receipts**: Ensure **Email Receipts** are enabled in Stripe Settings. You can add a "memo" to the receipt that includes the download link.

### Recommended Free Tools for File Hosting:
*   **Google Drive**: Upload the PDF, right-click -> **Share** -> Set to **"Anyone with the link can view"**.
*   **Dropbox**: Similar to Google Drive; provides a direct download link.
*   **Payhip (Alternative)**: If you want a tool that handles both the sale AND the file hosting, Payhip has a free tier (they take a 5% transaction fee).

---

## 4. Pricing & Fees
*   **Transaction Fees**: 2.9% + $0.30 per successful transaction.
*   **Monthly Fee**: $0. You only pay when you make a sale.
*   **Payouts**: In the US, payouts happen on a **rolling 2-day basis** (T+2). Your first payout may take up to 7–14 days for security reasons.

---

## 5. Step-by-Step for the Owner
1.  **Register**: Create and activate your account at [Stripe.com](https://stripe.com).
2.  **Verify**: Enter your bank info and Tax ID (SSN/EIN).
3.  **Upload Files**: Upload your worksheets to **Google Drive** and get the "Share" links.
4.  **Create Products**: In Stripe, go to **More** > **Product Catalogue** and add each worksheet pack with its price.
5.  **Generate Links**: Create a **Payment Link** for each product.
6.  **Set Fulfillment**: In the "After payment" tab, paste your Google Drive link into the redirect URL field.
7.  **Go Live**: Copy the generated link (e.g., `buy.stripe.com/abc123`) and send it to the Web Developer to add to the site.
