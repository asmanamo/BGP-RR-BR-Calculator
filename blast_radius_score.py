import math
import matplotlib.pyplot as plt

def calculate_blast_radius(total_nodes, shared_points):
    if shared_points == 0: return 0
    impact_per_point = total_nodes / shared_points
    score = (impact_per_point / total_nodes) * 100
    return round(score, 2)

# Parameters
total_nodes = 200
shared_points_range = range(1, 21)  # Try 1 to 20 shared points

# Calculate scores
scores = [calculate_blast_radius(total_nodes, sp) for sp in shared_points_range]

# Plot
plt.figure(figsize=(8,5))
plt.plot(shared_points_range, scores, marker='o', color='steelblue')
plt.title("Blast Radius vs Shared Points")
plt.xlabel("Number of Shared Points (Route Reflectors)")
plt.ylabel("Shared Fate Liability Score (%)")
plt.grid(True)

# Highlight two scenarios
ai_design = calculate_blast_radius(total_nodes, 2)
arch_design = calculate_blast_radius(total_nodes, 8)
plt.scatter([2,8], [ai_design, arch_design], color='red', zorder=5)
plt.text(2, ai_design+0.5, f"AI Design: {ai_design}%", ha='center', color='red')
plt.text(8, arch_design+0.5, f"Architect Design: {arch_design}%", ha='center', color='red')

plt.show()
