from email.header import decode_header

def decode_email_header(header_value):
    decoded_parts = decode_header(header_value)
    decoded_string = ""
    for part, encoding in decoded_parts:
        if isinstance(part, bytes):
            decoded_string += part.decode(encoding if encoding else "utf-8", errors='replace')
        else:
            decoded_string += str(part)
    return decoded_string


