USE cs580;

LOAD DATA LOCAL INFILE '/Users/jaaswandkutre/Desktop/CS580-Project/CS580-Project/data/problem5_selective_4line/R1.txt'
INTO TABLE R1
FIELDS TERMINATED BY ' '
LINES TERMINATED BY '\n';

LOAD DATA LOCAL INFILE '/Users/jaaswandkutre/Desktop/CS580-Project/CS580-Project/data/problem5_selective_4line/R2.txt'
INTO TABLE R2
FIELDS TERMINATED BY ' '
LINES TERMINATED BY '\n';

LOAD DATA LOCAL INFILE '/Users/jaaswandkutre/Desktop/CS580-Project/CS580-Project/data/problem5_selective_4line/R3.txt'
INTO TABLE R3
FIELDS TERMINATED BY ' '
LINES TERMINATED BY '\n';

LOAD DATA LOCAL INFILE '/Users/jaaswandkutre/Desktop/CS580-Project/CS580-Project/data/problem5_selective_4line/R4.txt'
INTO TABLE R4
FIELDS TERMINATED BY ' '
LINES TERMINATED BY '\n';

SELECT COUNT(*) FROM R1;
SELECT COUNT(*) FROM R2;
SELECT COUNT(*) FROM R3;
SELECT COUNT(*) FROM R4;
