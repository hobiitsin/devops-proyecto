import boto3

# Conexion a AWS
s3 = boto3.client('s3')
ec2 = boto3.client('ec2', region_name='us-east-1')

# 1. Listar buckets de S3
print("=== Buckets de S3 ===")
buckets = s3.list_buckets()
for bucket in buckets['Buckets']:
    print(f" - {bucket['Name']}")

# 2. Listar objetos dentro del bucket
print("\n=== Objetos en devops-lab-javier-2026 ===")
objetos = s3.list_objects_v2(Bucket='devops-lab-javier-2026')
if 'Contents' in objetos:
    for obj in objetos['Contents']:
        print(f" - {obj['Key']}")
else:
    print(" El bucket esta vacio.")

# 3. Reporte de instancias EC2
print("\n=== Instancias EC2 ===")
instancias = ec2.describe_instances()
for reserva in instancias['Reservations']:
    for instancia in reserva['Instances']:
        print(f" - ID: {instancia['InstanceId']} | Estado: {instancia['State']['Name']} | Tipo: {instancia['InstanceType']}")

