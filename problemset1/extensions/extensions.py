def extension():
    filename=input("File Name: ").lower().strip()
    if filename.endswith(".jpg") or filename.endswith(".jpeg"):
        print("image/jpeg")
    elif filename.endswith("pdf"):
        print("application/pdf")
    elif filename.endswith("gif"):
        print("image/gif")
    elif filename.endswith("png"):
        print("image/png")
    elif filename.endswith("txt"):
        print("text/plain")
    elif filename.endswith("zip"):
        print("application/zip")
    else:
        print("application/octet-stream")
extension()
