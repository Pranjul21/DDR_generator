import fitz
import os

def extract_pdf_data(file_path, output_folder):
    document = fitz.open(file_path)

    collected_text = ""
    images_list = []

    os.makedirs(output_folder, exist_ok=True)

    for page_index, page in enumerate(document):
        page_text = page.get_text()
        collected_text += f"\n--- Page {page_index + 1} ---\n{page_text}"

        page_images = page.get_images(full=True)

        for image_index, image in enumerate(page_images):
            xref = image[0]
            image_data = document.extract_image(xref)
            image_bytes = image_data["image"]

            file_name = f"{output_folder}/page{page_index + 1}_img{image_index}.png"

            with open(file_name, "wb") as file:
                file.write(image_bytes)

            images_list.append({
                "page": page_index + 1,
                "path": file_name
            })

    return {
        "text": collected_text,
        "images": images_list
    }