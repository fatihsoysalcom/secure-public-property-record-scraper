import hashlib
import hmac
import json


class PropertyRecordScraper:
    """Simulates scraping public property records with data provenance controls."""

    def __init__(self, secret_key: str):
        self.secret_key = secret_key.encode("utf-8")

    def fetch_and_sign_record(self, raw_html_content: str, parcel_id: str) -> dict:
        """Simulates fetching a record and generating a cryptographic provenance hash.

        Ensures the data integrity and origin tracking for real estate records.
        """
        # Generate a SHA-256 HMAC based on the content to prove integrity and origin
        h = hmac.new(self.secret_key, raw_html_content.encode("utf-8"), hashlib.sha256)
        provenance_signature = h.hexdigest()

        # Extracted structured record (simulated parsing)
        record = {
            "parcel_id": parcel_id,
            "raw_data_hash": hashlib.sha256(
                raw_html_content.encode("utf-8")
            ).hexdigest(),
            "provenance_signature": provenance_signature,
            "status": "verified_authentic",
        }
        return record

    def verify_record(self, record: dict, raw_html_content: str) -> bool:
        """Verifies that the record has not been tampered with since collection."""
        h = hmac.new(self.secret_key, raw_html_content.encode("utf-8"), hashlib.sha256)
        expected_signature = h.hexdigest()
        return hmac.compare_digest(
            expected_signature, record["provenance_signature"]
        )


if __name__ == "__main__":
    # Example usage for public property records (Tapu Kayıtları)
    secret = "resmi-kurum-guvenlik-anahtari"
    scraper = PropertyRecordScraper(secret)

    # Simulated raw HTML response from a public land registry page
    raw_page_content = "<html><body><div>Ada: 1045, Parsel: 12, Malik: Hazine</div></body></html>"

    # 1. Fetch and apply provenance controls
    scraped_record = scraper.fetch_and_sign_record(
        raw_page_content, parcel_id="1045/12"
    ):
    print("--- Scraped Record with Provenance Controls ---")
    print(json.dumps(scraped_record, indent=4))

    # 2. Verify integrity later
    is_valid = scraper.verify_record(scraped_record, raw_page_content)
    print(f"\nRecord Integrity Verified: {is_valid}")

    # 3. Test tampering detection
    tampered_content = "<html><body><div>Ada: 1045, Parsel: 12, Malik: Sahte Sahip</div></body></html>"
    is_tampered_valid = scraper.verify_record(scraped_record, tampered_content)
    print(f"Tampered Record Integrity Verified: {is_tampered_valid}")
