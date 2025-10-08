# Image to Binary and Back
def image_to_binary(file_path):
    with open(file_path, 'rb') as file:
        binary_data = file.read()
        binary_string = ''.join(format(byte, '08b') for byte in binary_data)
    return binary_string

def binary_to_image(binary_string, output_path):
    byte_data = bytes(int(binary_string[i:i+8], 2) for i in range(0, len(binary_string), 8))
    with open(output_path, 'wb') as file:
        file.write(byte_data)

# Convert image to binary
image_path = "example.jpg"  # Replace with your image file path
binary_result = image_to_binary(image_path)
print(f"First 100 bits: {binary_result[:100]}...")

# Convert binary back to image
output_image_path = "reconstructed.jpg"
binary_to_image(binary_result, output_image_path)
print(f"Image saved as {output_image_path}")