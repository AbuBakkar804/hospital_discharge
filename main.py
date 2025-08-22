from modules.logger import setup_logger
from modules.input_handler import load_patient_data
from modules.qr_generator import generate_qr
from modules.pdf_template import generate_pdf
import logging

def main():
    setup_logger()
    logging.info("Started Discharge Summary Generator")

    try:
        data = load_patient_data("data/sample_patient.json")
        qr_path = generate_qr(f"{data['name']} | ID: {data['patient_id']} | admitted: {data['admitted']} | Discharge: {data['discharge']}")
        output_pdf = generate_pdf(data, qr_path)
        logging.info(f"PDF Generated: {output_pdf}")
        print("Discharge summary generated successfully.")
    except Exception as e:
        logging.error(f"Error occurred: {e}")
        print(f" Error: {e}")

if __name__ == "__main__":
    main()