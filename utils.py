def convert_size(size):
    if size < 1024:
        return f"{size} Bytes"
    elif size < 1024 * 1024:
        kb = size / 1024
        return f"{kb:.2f} KB"
    else:
        mb = size / (1024 * 1024)
        return f"{mb:.2f} MB"
