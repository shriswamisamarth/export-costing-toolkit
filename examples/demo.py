import sys
sys.path.insert(0, "src")
from export_costing import bags_needed, cbam_flag, landed_cost

print("20t in 25kg bags:", bags_needed(20, 25))
print(landed_cost(100, 800, freight_total=16000, insurance_total=800, duty_percent=5))
print(cbam_flag(True, "7318.15", verified_emissions=False))
