import sys

shoes = int(sys.argv[0])
clothes = int(sys.argv[1])
smartphone = int(sys.argv[2])
smartwatch = int(sys.argv[3])

total = shoes + clothes + smartphone + smartwatch

print("\n----Product Prices----\n")
print("Shoes:", shoes)
print("Clothes:", clothes)
print("Smartphone:", smartphone)
print("Smartwatch:", smartwatch)
print("Total Purchase Amount:", total)