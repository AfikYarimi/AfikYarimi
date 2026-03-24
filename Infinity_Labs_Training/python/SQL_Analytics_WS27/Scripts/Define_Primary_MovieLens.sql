USE MovieLens_100k;

ALTER TABLE Ratings ADD PRIMARY KEY (`User ID`, `Movie ID`, `Timestamp`);
ALTER TABLE Movies ADD PRIMARY KEY (`Movie ID`);
ALTER TABLE Users ADD PRIMARY KEY (`User ID`);