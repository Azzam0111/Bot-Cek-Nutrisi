from tf_keras.models import load_model
from PIL import Image, ImageOps
import numpy as np

INFO_NUTRISI = {
    "Dada Ayam": (
        "**Dada Ayam (100g)**\n"
        "- Kalori: ~165 kkal | Protein: ~31g | Lemak: ~3.6g | Kolesterol: ~85mg\n"
        "- **Manfaat:** Sumber protein tinggi dan rendah lemak, cocok untuk menjaga massa otot, diet, maupun pola makan sehat.\n"
        "- **Dampak jika berlebihan:** Beban kerja ginjal dapat meningkat jika asupan protein terlalu tinggi tanpa diimbangi minum air putih yang cukup."
    ),
    "Telur Rebus": (
        "**Telur Rebus (1 butir)**\n"
        "- Kalori: ~78 kkal | Protein: ~6g | Lemak: ~5g | Kolesterol: ~186mg\n"
        "- **Manfaat:** Kaya protein lengkap, vitamin, dan mineral yang baik untuk energi harian dan pemulihan tubuh.\n"
        "- **Dampak jika berlebihan:** Asupan kolesterol harian bisa berlebih jika mengonsumsi kuning telur terlalu banyak setiap hari."
    ),
    "Nasi Putih": (
        "**Nasi Putih (1 centong / 100g)**\n"
        "- Kalori: ~130 kkal | Protein: ~2.7g | Lemak: ~0.3g | Kolesterol: 0mg\n"
        "- **Manfaat:** Sumber karbohidrat utama penghasil energi cepat untuk aktivitas sehari-hari.\n"
        "- **Dampak jika berlebihan:** Surplus kalori dapat menumpuk menjadi lemak tubuh dan memicu lonjakan kadar gula darah."
    ),
    "Gorengan": (
        "**Gorengan (1 potong)**\n"
        "- Kalori: ~140–180 kkal | Protein: ~2g | Lemak: ~10–15g | Kolesterol: Tinggi (lemak trans)\n"
        "- **Catatan Nutrisi:** Tinggi kalori dan lemak jenuh namun rendah protein dan serat.\n"
        "- **Dampak jika berlebihan:** Meningkatkan risiko penumpukan lemak jahat (LDL), penyumbatan pembuluh darah, dan radang tenggorokan."
    ),
}


def get_class(model_path, labels_path, image_path):
    np.set_printoptions(suppress=True)
    model = load_model(model_path, compile=False)
    class_names = open(labels_path, "r").readlines()

    data = np.ndarray(shape=(1, 224, 224, 3), dtype=np.float32)
    image = Image.open(image_path).convert("RGB")

    size = (224, 224)
    image = ImageOps.fit(image, size, Image.Resampling.LANCZOS)

    image_array = np.asarray(image)
    normalized_image_array = (image_array.astype(np.float32) / 127.5) - 1
    data[0] = normalized_image_array

    prediction = model.predict(data)
    index = np.argmax(prediction)
    class_name = class_names[index].strip()
    confidence_score = prediction[0][index]

    nama_makanan = class_name.split(" ", 1)[1] if " " in class_name else class_name

    if confidence_score < 0.75:
        return f"Hmm, AI kurang yakin ini makanan apa🤔 (Akurasi: {confidence_score*100:.1f}%). Coba deketin fotonya dan perjelas!"

    detail = INFO_NUTRISI.get(nama_makanan, "Data nutrisi belum ditambahkan untuk makanan ini.")
    return f"Terdeteksi: **{nama_makanan}** (Akurasi: {confidence_score*100:.1f}%)\n\n{detail}"
