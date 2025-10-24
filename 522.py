import os
import base64

def image_to_base64(image_path):
    with open(image_path, "rb") as image_file:
        encoded_string = base64.b64encode(image_file.read())
        return encoded_string.decode('utf-8')

def main():
    while True:
        image_path = input("请输入图片的完整路径: ")
        
        # 检查文件是否存在
        if not os.path.exists(image_path):
            print("错误：文件不存在，请重新输入。")
            continue
        
        print("检测到文件，开始转换中...")
        
        # 转换图片到Base64编码
        base64_encoded_image = image_to_base64(image_path)
        
        # 保存到根目录下的文本文件中
        base64_file_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "image_base64.txt")
        with open(base64_file_path, "w") as base64_file:
            base64_file.write(base64_encoded_image)
        
        print("图片已成功转换为Base64编码，并保存到根目录下的image_base64.txt文件中。")

if __name__ == "__main__":
    main()
