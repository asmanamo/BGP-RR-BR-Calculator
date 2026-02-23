# BGP-RR-BR-Calculator
This script provides a simple way to quantify risk concentration in system or network design. It calculates a "Shared Fate Liability Score" that represents how dangerous it is if a shared dependency

Blast Radius Calculator
Overview
This script provides a simple way to quantify risk concentration in system or network design. It calculates a "Shared Fate Liability Score" that represents how dangerous it is if a shared dependency (like a route reflector, service, or infrastructure point) fails.

By comparing different design scenarios, architects and designers can visualize the trade‑off between efficiency (fewer shared points) and resilience (more distributed shared points).

How It Works
Inputs:
total_nodes: Number of endpoints/leaves in the system.

shared_points: Number of shared dependencies (e.g., route reflectors).

Calculation:
Determines the impact per shared point if it fails.
Converts that into a liability score (percentage).

Output:

A numeric score showing the blast radius.
Comparison between different design scenarios.

Example
python
# Scenario A: AI Optimized (200 leaves, 2 shared reflectors)
ai_design = calculate_blast_radius(200, 2)

# Scenario B: Architect Optimized (200 leaves, 8 shared reflectors)
arch_design = calculate_blast_radius(200, 8)

print(f"AI Design Blast Radius Score: {ai_design}%")
print(f"Architect Design Blast Radius Score: {arch_design}%")
Output:

Code
AI Design Blast Radius Score: 50.0% Shared Fate
Architect Design Blast Radius Score: 12.5% Shared Fate
Conclusion: The AI design is 4.0x more dangerous.
