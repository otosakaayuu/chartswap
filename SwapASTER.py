import pandas as pd
import plotly.graph_objects as go
import webbrowser
import os
import random


def run_sql_to_plotly_workflow():
    """
    Menyimulasikan workflow lengkap:
    1. Data mentah (dari "Gudang" / Database)
    2. Query SQL (memfilter data mentah pakai Pandas)
    3. Agregasi / "SUM" (menghitung total harian)
    4. Visualisasi (membuat chart Plotly dari hasil query)
    """

    # === 1. SIMULASI "GUDANG" / DATABASE MENTAH ===
    # Di dunia nyata, data ini ada di database (Dune, BigQuery)
    # Ini adalah data mentah, SANGAT berantakan.

    print("Membuat simulasi database transaksi mentah...")
    data_mentah = []
    projects = ['Aster', 'Hype', 'Lainnya']
    tx_types = ['Swap', 'Deposit', 'Withdraw']
    dates = pd.date_range(start='2025-10-01', periods=30, freq='D')

    for _ in range(1000):  # Buat 1000 transaksi acak
        data_mentah.append({
            'timestamp': random.choice(dates),
            'project': random.choice(projects),
            'tx_type': random.choice(tx_types),
            'value_usd': random.randint(50, 5000)
        })

    df = pd.DataFrame(data_mentah)
    df['date'] = df['timestamp'].dt.date  # Ubah ke tanggal saja

    print(f"Database mentah dibuat dengan {len(df)} transaksi.")
    # print("Contoh data mentah:\n", df.head()) # <-- Bisa di-uncomment untuk lihat datanya

    # === 2. SIMULASI "QUERY SQL" (Filtering via Pandas) ===
    # PERTANYAAN: "Saya ingin mengambil SEMUA transaksi 'Swap'
    #             dari project 'Aster' yang nilainya di atas $1000"
    #
    # QUERY SQL-nya akan terlihat seperti ini:
    # SELECT * FROM transactions
    # WHERE project = 'Aster'
    # AND tx_type = 'Swap'
    # AND value_usd > 1000;

    print("Menjalankan 'Query SQL' (filtering Pandas)...")

    df_filtered = df[
        (df['project'] == 'Aster') &
        (df['tx_type'] == 'Swap') &
        (df['value_usd'] > 1000)
        ]

    print(f"Query berhasil! Ditemukan {len(df_filtered)} transaksi yang cocok.")
    # print("Contoh data terfilter:\n", df_filtered.head()) # <-- Bisa di-uncomment

    # === 3. "SUM" / AGREGASI (Pandas GROUP BY) ===
    # PERTANYAAN: "Sekarang, hitung total volume (SUM) harian dari data itu"
    #
    # QUERY SQL-nya:
    # SELECT date, SUM(value_usd)
    # FROM (query_langkah_2)
    # GROUP BY date;

    print("Menghitung SUM (agregasi harian)...")
    df_daily_sum = df_filtered.groupby('date')['value_usd'].sum().reset_index()

    print("SUM berhasil dihitung.")
    # print("Data teragregasi:\n", df_daily_sum.head()) # <-- Bisa di-uncomment

    # === 4. VISUALISASI HASIL "SUM" (Plotly) ===
    print("Membuat visualisasi Plotly dari hasil query...")

    fig = go.Figure()

    fig.add_trace(go.Bar(
        x=df_daily_sum['date'],
        y=df_daily_sum['value_usd'],
        name="Volume 'Aster' (Swap > $1000)",
        marker_color='purple'
    ))

    fig.update_layout(
        title_text="Hasil 'Query' SQL Anda: Total Volume Harian 'Aster' (Swap > $1000)",
        xaxis_title="Tanggal",
        yaxis_title="Total Volume (USD)",
        height=600,
        legend_title="Metrics"
    )

    # === 5. PUBLISH & BUKA OTOMATIS ===
    output_file = "sql_workflow_dashboard.html"
    fig.write_html(output_file)

    print(f"Dashboard berhasil dibuat! Buka file ini di browser Anda: {output_file}")

    try:
        file_path = os.path.abspath(output_file)
        print(f"Mencoba membuka {file_path} di browser...")
        webbrowser.open_new_tab(f'file://{file_path}')
    except Exception as e:
        print(f"Gagal membuka browser secara otomatis. Error: {e}")
        print(f"Silakan buka file secara manual: {file_path}")


# Jalankan fungsi utama
if __name__ == "__main__":

    run_sql_to_plotly_workflow()
