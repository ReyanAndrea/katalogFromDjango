from django.shortcuts import render, get_object_or_404

# Data produk hardcoded (tidak perlu database)
PRODUK = [
    {
        'id': 1,
        'nama': 'Laptop Gaming ASUS ROG',
        'harga': 18500000,
        'kategori': 'Elektronik',
        'stok': 12,
        'deskripsi': 'Laptop gaming performa tinggi dengan prosesor Intel Core i7 generasi terbaru, RAM 16GB DDR5, dan GPU NVIDIA RTX 4060. Layar 144Hz FHD memastikan pengalaman gaming yang mulus dan responsif. Dilengkapi sistem pendingin ROG yang canggih.',
        'spesifikasi': {
            'Prosesor': 'Intel Core i7-13700H',
            'RAM': '16GB DDR5',
            'Storage': '512GB NVMe SSD',
            'GPU': 'NVIDIA RTX 4060 8GB',
            'Layar': '15.6" FHD 144Hz',
            'OS': 'Windows 11 Home',
        },
        'emoji': '💻',
    },
    {
        'id': 2,
        'nama': 'Smartphone Samsung Galaxy S24',
        'harga': 12999000,
        'kategori': 'Smartphone',
        'stok': 25,
        'deskripsi': 'Smartphone flagship terbaru dari Samsung dengan layar Dynamic AMOLED 2X 6.2 inci, kamera utama 50MP, dan baterai 4000mAh. Didukung chipset Exynos 2400 yang powerful dan dukungan AI Galaxy terbaru.',
        'spesifikasi': {
            'Chipset': 'Exynos 2400',
            'RAM': '8GB',
            'Storage': '256GB',
            'Kamera Utama': '50MP f/1.8',
            'Layar': '6.2" Dynamic AMOLED 2X',
            'Baterai': '4000mAh',
        },
        'emoji': '📱',
    },
    {
        'id': 3,
        'nama': 'Headphone Sony WH-1000XM5',
        'harga': 4750000,
        'kategori': 'Audio',
        'stok': 8,
        'deskripsi': 'Headphone over-ear premium dengan noise cancelling terbaik di kelasnya. Menghadirkan suara jernih dan detail dengan driver 30mm dan dukungan LDAC untuk audio hi-res. Baterai tahan hingga 30 jam pemakaian.',
        'spesifikasi': {
            'Driver': '30mm Dynamic',
            'Koneksi': 'Bluetooth 5.2 / 3.5mm',
            'Baterai': '30 jam (ANC on)',
            'Fitur': 'Active Noise Cancelling',
            'Mikrofon': '8 mikrofon built-in',
            'Berat': '250 gram',
        },
        'emoji': '🎧',
    },
    {
        'id': 4,
        'nama': 'Mechanical Keyboard Keychron K6',
        'harga': 1350000,
        'kategori': 'Aksesori',
        'stok': 30,
        'deskripsi': 'Keyboard mekanikal compact 65% dengan switch Gateron G Pro Red yang ringan dan responsif. Kompatibel dengan Windows dan macOS, dilengkapi RGB backlight per tombol dan baterai 4000mAh untuk pemakaian wireless.',
        'spesifikasi': {
            'Layout': '65% (68 tombol)',
            'Switch': 'Gateron G Pro Red',
            'Koneksi': 'Bluetooth 5.1 / USB-C',
            'Baterai': '4000mAh',
            'Backlight': 'RGB per-key',
            'Kompatibilitas': 'Windows & macOS',
        },
        'emoji': '⌨️',
    },
    {
        'id': 5,
        'nama': 'Monitor LG UltraWide 29"',
        'harga': 5200000,
        'kategori': 'Elektronik',
        'stok': 5,
        'deskripsi': 'Monitor ultrawide 29 inci dengan rasio aspek 21:9 dan resolusi 2560x1080. Panel IPS dengan refresh rate 100Hz cocok untuk multitasking dan content creation. Dilengkapi HDR10 dan AMD FreeSync untuk pengalaman visual maksimal.',
        'spesifikasi': {
            'Ukuran': '29 inci',
            'Resolusi': '2560x1080 (UWFHD)',
            'Panel': 'IPS',
            'Refresh Rate': '100Hz',
            'HDR': 'HDR10',
            'Port': '2x HDMI, 1x DisplayPort',
        },
        'emoji': '🖥️',
    },
]


def homepage(request):
    total_produk = len(PRODUK)
    featured = PRODUK[:3]
    return render(request, 'katalog/homepage.html', {
        'total_produk': total_produk,
        'featured': featured,
    })


def daftar_produk(request):
    return render(request, 'katalog/daftar_produk.html', {
        'produk_list': PRODUK,
    })


def detail_produk(request, id):
    produk = next((p for p in PRODUK if p['id'] == id), None)
    if produk is None:
        from django.http import Http404
        raise Http404("Produk tidak ditemukan")
    return render(request, 'katalog/detail_produk.html', {
        'produk': produk,
        'produk_lain': [p for p in PRODUK if p['id'] != id][:3],
    })


def kontak(request):
    return render(request, 'katalog/kontak.html')
