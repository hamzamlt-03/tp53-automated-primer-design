install.packages("ggplot2")
# Load the ggplot2 package for data visualization
library(ggplot2)
# Create a small dataset of 5 primer candidates with their Tm and GC content
primer_data <- data.frame(
  Candidate = c("Pair 1", "Pair 2", "Pair 3", "Pair 4", "Pair 5"),
  Tm = c(60.18, 59.50, 60.80, 58.90, 61.20),
  GC_Percent = c(50.0, 45.0, 55.0, 40.0, 60.0)
)
# Create a bar chart of the melting temperatures for each primer pair
ggplot(data = primer_data, aes(x = Candidate, y = Tm)) +
  geom_col(fill = "steelblue") +
  labs(
    title = "Melting Temperatures of TP53 Primer Candidates",
    x = "Primer Pair",
    y = "Melting Temperature (°C)"
  ) +
  theme_minimal()
# Save the plot as a high-resolution PNG image
ggsave("TP53_Primer_Tm_Plot.png", width = 8, height = 5, dpi = 300)
