# Satellite Image Analysis using OpenCV

## Overview
This project demonstrates basic image processing techniques using Python and OpenCV on satellite images. The goal is to analyze different types of regions such as urban areas, forests, water bodies, and industrial zones using simple computer vision methods.

---

## What This Project Does

For each input image, the following steps are performed:

1. Convert the image to grayscale  
2. Apply Gaussian Blur to remove noise  
3. Perform edge detection using the Canny algorithm  
4. Apply thresholding to segment the image  
5. Detect contours (boundaries)  
6. Draw contours on the original image  

---

## Techniques Used

- Grayscale Conversion  
- Gaussian Blur  
- Canny Edge Detection  
- Thresholding  
- Contour Detection  

---

## Input Images

The project uses a small set of satellite or aerial images, including:

- Urban (city areas)  
- Industrial regions  
- Forest areas  
- Water bodies  

---

## Observations

- Urban and industrial areas show clear and structured edges  
- Forest regions produce dense and irregular edge patterns  
- Water bodies have fewer edges due to smooth surfaces  

---

## Project Structure

```
project/
 ├── images/        # Input images
 ├── outputs/       # Processed images
 └── main.py        # Main script
```

---

## How to Run

1. Install required libraries:

```
pip install opencv-python numpy
```

2. Place your images inside the `images` folder  

3. Run the script:

```
python main.py
```

4. Check the results in the `outputs` folder  

---

## Output

For each input image, the following outputs are generated:

- Grayscale image  
- Edge-detected image  
- Thresholded image  
- Image with contours drawn  

---

## Sample Output

![Output](Outputs/Industry1_contours.jpg)

## Applications

- Satellite image analysis  
- Land feature detection  
- Understanding basic computer vision techniques  

---

## Conclusion

This project shows how simple image processing techniques can be used to extract useful patterns from satellite images. It also highlights how different types of terrain produce different edge characteristics.