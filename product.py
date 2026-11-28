import sys

shoes = float(sys.argv[1])
clothes = float(sys.argv[2])
smartphone = float(sys.argv[3])
smartwatch = float(sys.argv[4])

total = shoes + clothes + smartphone + smartwatch

print("\n----Product Prices----\n")
print("Shoes:", shoes)
print("Clothes:", clothes)
print("Smartphone:", smartphone)
print("Smartwatch:", smartwatch)
print("Total Purchase Amount:", total)