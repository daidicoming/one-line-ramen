import os

RECIPE = (
    "Simmer 2 chicken thighs,20g ginger,3 scallions in 1L water 25min,skim; "
    "season 3T soy,1T mirin,1t sesame oil; cook 120g ramen 90s; top chicken,"
    "6.5min egg,nori,chili oil; whisk 1t tahini in till glossy."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(RECIPE)
