import random
import time

# ==========================================
# Nama : Muhammad Najwan A
# NRP  : 152024079
# Mata Kuliah: KOMPUTASI PARALEL & SISTEM TERDISTRIBUSI
# ==========================================

def static_analysis_nrp_even():
    """
    Simulasi Static Uneven Distribution (Untuk NRP Genap)
    Menunjukkan kapan distribusi mencapai titik ideal.
    """
    print(">>> EXECUTING: STATIC UNEVEN DISTRIBUTION ANALYSIS")
    nodes = {
        'Server_Alpha': 120, 
        'Server_Beta': 80, 
        'Server_Gamma': 40
    }
    
    total_tasks = sum(nodes.values())
    ideal_point = total_tasks / len(nodes)
    
    print(f"Total Load: {total_tasks} units")
    print(f"Target Ideal per Node: {ideal_point:.2f} units\n")
    
    for name, load in nodes.items():
        gap = load - ideal_point
        status = "REACHED IDEAL" if gap == 0 else f"GAP TO IDEAL: {gap:+.2f}"
        print(f"[{name}] Load: {load} | Status: {status}")
    print("-" * 40)

def dynamic_analysis_nrp_uneven():
    """
    Simulasi Dynamic Distribution (Untuk NRP Ganjil - 152024079)
    Menunjukkan kalkulasi Expected Optimal Time.
    """
    print(">>> EXECUTING: DYNAMIC DISTRIBUTION OPTIMAL TIME")
    total_data = 750 # unit data
    # Simulasi kecepatan yang berubah-ubah (dynamic)
    dynamic_speed = random.uniform(15.5, 45.0) 
    
    # Rumus: Waktu Optimal = Total Beban / Kecepatan Saat Ini
    expected_optimal_time = total_data / dynamic_speed
    
    print(f"Data Volume: {total_data} MB")
    print(f"Current Network Speed: {dynamic_speed:.2f} Mbps")
    print(f"Estimated Optimal Completion Time: {expected_optimal_time:.4f} seconds")
    print("-" * 40)

if __name__ == "__main__":
    print(f"IDENTITAS: Muhammad Najwan A | 152024079\n")
    static_analysis_nrp_even()
    dynamic_analysis_nrp_uneven()