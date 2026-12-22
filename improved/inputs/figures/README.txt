PLACE HERE p22_img0.png: the image of Figure 9 of the paper (the bar chart of adoption by country), which is embedded in PDF page 22 of
"Macroeconomic productivity gains from Artificial Intelligence in G7 economies" (OECD Artificial Intelligence Papers No. 41, June 2025,
https://doi.org/10.1787/a5319ab5-en). The figure is the authors' and is not copied in this repository.
Save the embedded image, for example with PyMuPDF:
    import fitz; doc = fitz.open("paper.pdf"); fitz.Pixmap(doc, doc[21].get_images()[0][0]).save("inputs/figures/p22_img0.png")
The image used by the census project is 1378 by 661 pixels; the code reads column positions in pixels (XCOL in code/02_speeds.py), so a
re-rendered or resized image will not work. Its sha256 is 994f6767227bc2bef722842a3296daf1e60a20c17187359acd8f02bbce0879a4
