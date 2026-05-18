mensual=60000
envio=8000


while True:
  try:
      edad_usuario=int(input("Ingrese su edad: "))
      if type(edad_usuario) != int:
         raise ValueError
      else:
            break
  except ValueError:
     print("ERROR: Debe ingresar solo numeros")  

while True:
   try:
      tramo_usuario=input("Ingrese su tramo (A, B, C o D): ").upper()
      if tramo_usuario not in ["A", "B", "C", "D"]:
         raise ValueError
      else:
            break
   except ValueError:
      print("ERROR: Debe ingresar un tramo válido (A, B, C o D)")

descuento_medi=0
if edad_usuario <= 30:
   if tramo_usuario in ["A", "B"]:
      descuento_medi=0.18
   else:
      descuento_medi=0.12
elif 31 <= edad_usuario <=60:
   if tramo_usuario in ["A", "B"]:
      descuento_medi=0.12
   else:
      descuento_medi=0.08
else:
   descuento_medi= 0
valor_final= mensual - (mensual * descuento_medi)

descuebto_envio=0
if tramo_usuario in ["A", "B"]:
   descuebto_envio=0.10
if edad_usuario>=35:
   descuebto_envio=0.02
valor_final_envio= envio - (envio * descuebto_envio)

total_final= valor_final + valor_final_envio

print(f"El valor final del medicamento es: {valor_final}")
print(f"El valor final del envío es: {valor_final_envio}")
print(f"El total final es: {total_final}")
