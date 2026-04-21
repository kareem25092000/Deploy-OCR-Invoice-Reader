import base64
def read_image_base64(path):
    with open(path ,"rb") as file:
        image_data = base64.b64encode(file.read()).decode("utf-8")
    return image_data