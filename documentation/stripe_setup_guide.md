# Guide: Setting Up Stripe Payment Links for Digital Worksheet Downloads

This guide explains how to set up a no-code digital download storefront using Stripe Payment Links. This is the fastest way to start selling worksheets without building a complex e-commerce backend.

## 1. Create your Digital Product in Stripe
Before generating a link, you must define what you are selling.
1.  Log in to your [Stripe Dashboard](https://dashboard.stripe.com/).
2.  Navigate to **Products** > **Add product**.
3.  **Name**: Enter the worksheet title (e.g., "Alphabet Phonics Pack - Kindergarten").
4.  **Description**: Add a brief summary of what's included.
5.  **Image**: Upload a high-quality thumbnail of your worksheet.
6.  **Tax Category**: Select **Digital Goods** (e.g., "Digital goods - educational"). This ensures Stripe calculates the correct sales tax (if Stripe Tax is enabled).
7.  **Price**: Set your price (One-time).
8.  Click **Save product**.

## 2. Generate the Payment Link
1.  From the Product page, click **Create payment link**.
2.  **Configuration**:
    *   **Collect customer's address**: Generally not needed for digital goods, but can be useful for tax compliance in some regions.
    *   **Allow promotion codes**: Enable if you want to run sales.
3.  Click **After payment** (Top tab). This is where fulfillment happens.

## 3. Set Up Digital Fulfillment (No-Code)
Since Stripe Payment Links do not host files directly, use one of these two methods:

### Method A: Custom Confirmation Page (Simplest)
1.  Select **Show confirmation page**.
2.  In the "Custom message" box, paste a clear instruction and link:
    > "Thank you for your purchase! You can download your worksheets immediately using the link below: [Your Download Link]"
3.  Ensure your download link (e.g., Google Drive or Dropbox) is set to "Anyone with the link can view/download."

### Method B: Redirect to Download Page (More Professional)
1.  Select **Don't show confirmation page**.
2.  Enter a **Redirect URL**. This can be:
    *   A hidden page on your website.
    *   A direct link to a PDF file hosted on your site.
    *   A landing page with a "Download Now" button.

## 4. Connecting Stripe to Your Storefront
Once the link is generated:
1.  Copy the **Payment Link URL** (e.g., `https://buy.stripe.com/...`).
2.  On your storefront (HTML page), create a button:
    ```html
    <a href="https://buy.stripe.com/your_unique_id" class="buy-button">
      Buy Pack - $5.00
    </a>
    ```
3.  Alternatively, use Stripe's **Buy Button** snippet (available in the Dashboard) which provides a pre-styled button.

## 5. Security & Best Practices
*   **File Hosting**: Use a service like Google Drive, Dropbox, or AWS S3. For Google Drive, use a "Shared Drive" if possible to keep it professional.
*   **Link Protection**: To prevent unauthorized sharing, consider using a service like **Gumroad** or **LemonSqueezy** if you need "one-time-use" download links. However, for a simple start, a password-protected PDF or a standard link is usually sufficient.
*   **Testing**: Always toggle **Test Mode** in Stripe, create a test link, and complete a "purchase" with a test card (e.g., `4242...`) to verify the fulfillment link works.

## 6. Action Items for the Owner
1.  **Stripe Account**: Ensure your Stripe account is fully verified to accept payments.
2.  **Stripe Tax**: Enable Stripe Tax in the dashboard if you want automatic sales tax calculation for different states/countries.
3.  **Hosting**: Upload your final PDFs to your chosen hosting provider and generate the sharing links.
