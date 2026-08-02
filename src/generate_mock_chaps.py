import json
import random
import uuid
import os
from datetime import datetime
from faker import Faker
from lxml import etree

fake = Faker('en_GB')

# Ensure directories exist
os.makedirs("data_lake/bronze", exist_ok=True)

def generate_raw_data():
    return {
        "message_id": f"BOE-{uuid.uuid4().hex[:8].upper()}",
        "uetr": str(uuid.uuid4()),
        "settlement_date": datetime.now().isoformat(),
        "instructed_amount": str(round(random.uniform(1000000, 500000000), 2)),
        "currency": random.choice(["GBP", "USD", "EUR"]),
        "debtor_name": fake.company(),
        "debtor_account": fake.iban(),
        "creditor_name": fake.company(),
        "creditor_account": fake.iban()
    }

def save_as_xml(data, filename):
    """ Corrected ISO 20022 pacs.008 XML Generator """
    # Create the root ISO 20022 Document
    root = etree.Element("Document", xmlns="urn:iso:std:iso:20022:tech:xsd:pacs.008.001.08")
    
    # Create the Credit Transfer block (The 'SubElement' fix)
    trf = etree.SubElement(root, "FIToFICstmrCdtTrf")
    
    # Map the data into the XML tags
    for key, value in data.items():
        child = etree.SubElement(trf, key)
        child.text = str(value)
    
    # Write to file with high-quality formatting
    with open(filename, 'wb') as f:
        f.write(etree.tostring(root, xml_declaration=True, encoding='UTF-8', pretty_print=True))

def main():
    print("🚜 Generating Hybrid Bronze Data (XML & JSON)...")
    
    # Generate a mix of 300 files
    for i in range(150):
        data = generate_raw_data()
        
        # Save as JSON
        with open(f"data_lake/bronze/payment_j_{i}.json", "w") as f:
            json.dump(data, f)
            
        # Save as XML (Fixed SubElement logic)
        xml_data = generate_raw_data()
        save_as_xml(xml_data, f"data_lake/bronze/payment_x_{i}.xml")
    
    print(f"✅ SUCCESS: 300 Mixed-Format ISO 20022 messages generated in 'data_lake/bronze'.")

if __name__ == "__main__":
    main()