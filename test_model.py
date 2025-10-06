from app.models.supplier import SupplierApplicationCreate

sample = SupplierApplicationCreate(
    company_name="Innovate Robotics",
    certifications=["ISO9001", "CE"],
    component_types=["Motor", "Sensor"]
)

print(sample.json())
