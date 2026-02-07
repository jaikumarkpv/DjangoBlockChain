import hashlib

def sha256_bytes(data):
    return "0x" + hashlib.sha256(data).hexdigest()

def generate_meta_hash(name,reg_no,course,year,pdf_hash):
    meta_string = f"{name}|{reg_no}|{course}|{year}|{pdf_hash}"
    return "0x" + hashlib.sha256(meta_string.encode()).hexdigest()

def derive_cert_id(pdf_hash):
    return pdf_hash[2:14]


def api_response(success=True, data=None, error=None):
    return {
        "success": success,
        "data": data,
        "error": error
    }
