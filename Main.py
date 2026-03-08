import cv2
import numpy as np
import matplotlib.pyplot as plt

def display_image(title, image):
    plt.figure(figsize=(8, 8))
    if len(image.shape) == 2:
        plt.imshow(image, cmap="gray")
    else:
        plt.imshow(cv2.cvtColor(image, cv2.COLOR_BGR2RGB))
    plt.title(title)
    plt.axis("off")
    plt.show()

def edge_detection():
    image_path = "4k image 2.jpg"
    image = cv2.imread(image_path)
    if image is None:
        print("Error: Image not found.")
    else:
        gray_image = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
        print("Press Any key")
        print("o - Show Original Image")
        print("s - Sobel Edge Detection")
        print("c - Canny Edge Detection")
        print("l - Laplacian Edge Detection")
        print("g - Gaussian Smoothing")
        print("m - Median filtering")
        print("ss - Save Image")
        print("e - Exit")
        while True:
            choice = input("Enter Your Choice: ")
            if choice == "o":
                display_image("Original Image", image)
            elif choice == "s":
                sobel_x = cv2.Sobel(gray_image, cv2.CV_64F, 1, 0, ksize=3)
                sobel_y = cv2.Sobel(gray_image, cv2.CV_64F, 0, 1, ksize=3)
                combine_sobel = cv2.bitwise_or(sobel_x.astype(np.uint8), sobel_y.astype(np.uint8))
                display_image("Sobel Edge Detection", combine_sobel)
            elif choice == "c":
                print("Adjust threshold for Canny (default 100 and 200)")
                lower = int(input("Enter Lower Threshold: "))
                upper = int(input("Enter Upper Threshold: "))
                edges = cv2.Canny(gray_image, lower, upper)
                display_image("Canny Edge Detection", edges)
            elif choice == "l":
                laplacian = cv2.Laplacian(gray_image, cv2.CV_64F)
                display_image("Laplacian Edge Detection", np.abs(laplacian).astype(np.uint8))
            elif choice == "g":
                kernel = int(input("Enter Kernel Size (Odd Number): "))
                p = cv2.GaussianBlur(image, (kernel, kernel), 0)
                display_image("Gaussian Image", p)
            elif choice == "m":
                kernel = int(input("Enter Kernel Size (Odd Number): "))
                m = cv2.medianBlur(image, kernel)
                display_image("Median Image", m)
            elif choice == "ss":
                cv2.imwrite("Saved_Image.jpg", image)
                print("Image saved as 'Saved_Image.jpg'")
            elif choice == "e":
                print("Exiting")
                break
            else:
                print("Invalid Choice")

edge_detection()