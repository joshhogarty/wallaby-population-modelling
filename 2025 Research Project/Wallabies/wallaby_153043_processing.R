library(readr)
library(dplyr)
library(ggplot2)
library(here)
library(readxl)

wallaby_collar_data <- read_csv(here("Wallabies/Data/data for Josh/wallaby_data_clean.csv"))
wallaby_153043 <- wallaby_collar_data |>
  filter(WallabyID == 153043) |>
  select(WallabyID, Date.Time.Local, x, y, Release.Date.Time, Recovered.Date.Time) |>
  arrange(Date.Time.Local)

write_csv(wallaby_153043, here("Wallabies/Data/wallaby_153043_data.csv"))
