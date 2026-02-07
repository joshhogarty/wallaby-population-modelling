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

# Pick a site, and for each replicate, find how many wallabies were observed
ardlui_wallabies <- wallaby_data_100 |>
  filter(Site == "Ardlui") |>
  select(!Site) |>
  group_by(Replicate) |>
  summarise(
    n_wallabies = n_distinct(WallabyID[Detected == 1 & !is.na(WallabyID)]),
    .groups = "drop"
  )

# Plot a histogram
wallaby_detection_plot_ardlui <- ggplot(ardlui_wallabies, aes(x = n_wallabies)) +
  geom_histogram(binwidth = 1, boundary = -0.5) +
  scale_x_continuous(breaks = 0:5) +
  labs(
    x = "Wallabies detected per run",
    y = "Frequency"
  )

# Save the plot
ggsave(
  filename = here("Wallabies/Plots/wallaby_detection_plot_ardlui.png"),
  plot = wallaby_detection_plot_ardlui,
  height = 3,
  width = 3
  )
