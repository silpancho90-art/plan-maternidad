from weasyprint import HTML

HTML("informe.html").write_pdf("Informe_Comparativo_Planes_Maternidad.pdf")
print("PDF generado correctamente.")
