import sys

shoes = float(sys.argv[0])
clothes = float(sys.argv[1])
smartphone = float(sys.argv[2])
smartwatch = float(sys.argv[3])

total = shoes + clothes + smartphone + smartwatch

print("\n----Product Prices----\n")
print("Shoes:", shoes)
print("Clothes:", clothes)
print("Smartphone:", smartphone)
print("Smartwatch:", smartwatch)
print("Total Purchase Amount:", total)