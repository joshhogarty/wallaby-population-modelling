library(readr)
library(dplyr)
library(ggplot2)
library(here)
library(readxl)

wallaby_data <- read_xlsx(here("Wallabies/Data/UAV_100-150-200_FINAL_reordered.xlsx"))

# Get only spacing of 100 meters and remove unnecessary columns
wallaby_data_100 <- wallaby_data |>
  filter(Spacing.m == 100) |>
  select(Site, 
         SurveyID,
         Replicate, 
         DateTime, 
         Dist_along_transect.m, 
         x, 
         y, 
         Detected, 
         WallabyID
  )

# For each survey ID, find how many wallabies were detected
wallabies_detected <- wallaby_data_100 |>
  group_by(SurveyID) |>
  summarise(
    n_wallabies = n_distinct(WallabyID[Detected == 1 & !is.na(WallabyID)]),
    .groups = "drop"
  )

# Plot a histogram
wallaby_detection_plot <- ggplot(wallabies_detected, aes(x = n_wallabies)) +
  geom_histogram(binwidth = 1, boundary = -0.5) +
  scale_x_continuous(breaks = 0:5) +
  labs(
    x = "Wallabies detected per survey",
    y = "Frequency"
  )

# Save the plot
ggsave(
  filename = here("Wallabies/Plots/wallaby_detection_plot_all_sites.png"),
  plot = wallaby_detection_plot,
  height = 3,
  width = 3
)