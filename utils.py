# utils.py

def hitung_rata(n1, n2, n3):
    return (n1 + n2 + n3) / 3

def status_lulus(rata):
    if rata >= 75:
        return "Lulus"
    else:
        return "Tidak Lulus"

def cari_tertinggi(data):
    return max(data, key=lambda x: x['rata'])

def cari_terendah(data):
    return min(data, key=lambda x: x['rata'])
