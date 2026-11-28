
def crcDivision(data, generator):
    data = list(data)
    dataLen = len(data)
    genLen = len(generator)

    for i in range(dataLen - genLen + 1):
        if data[i] == '1':
            for j in range(genLen):
                data[i + j] = (
                    '0' if data[i + j] == generator[j] else '1'
                )

    return ''.join(data)


# Main program
print("Enter the generation polynomial:")
generator = input()

genLen = len(generator)

print("Generator polynomial is CRC-CCITT:", generator)

print("Enter the message:")
message = input()

msgLen = len(message)

# Append zeros to the message
temp = message + '0' * (genLen - 1)

print("\nMessage polynomial appended with zeros:")
print(temp)

# Perform CRC division
temp = crcDivision(temp, generator)

# Extract checksum
checksum = temp[msgLen:]

print("Checksum (remainder):")
print(checksum)

# Append checksum to original message
message = message + checksum

print("\nMessage with checksum appended:")
print(message)

# Receive the transmitted message
print("Enter the received message:")
received = input()

# Perform CRC checking
temp = crcDivision(received, generator)

# Check remainder
remainder = temp[-(genLen - 1):]

if all(bit == '0' for bit in remainder):
    print("Received polynomial is error-free")
else:
    print("Received polynomial contains error")
