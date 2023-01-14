# Description Section
DESC shows_table ;
DESC lineup_comedians_table  ;
DESC show_comedians_table;
DESC venues_table ;

# Count Section
SELECT COUNT(*) FROM shows_table;
SELECT COUNT(*) FROM venues_table WHERE name = 'BKLYN Comedy Club';
SELECT COUNT(*) FROM comedians_table;

# Select Section
SELECT * FROM shows_table;
SELECT * FROM venues_table;
SELECT * FROM comedians_table;
SELECT * FROM show_comedians_table;
SELECT * FROM venues_table WHERE name LIKE "%Ditty%";
SELECT * FROM comedians_table WHERE last_name  REGEXP "w?ner";
SELECT * FROM venues_table WHERE name REGEXP "stand";

SELECT * FROM venues_table WHERE name LIKE '%Greenpoint%' AND room = 'Main';

# Delete Section
DELETE FROM show_comedians_table WHERE s_id = 1672;
DELETE FROM shows_table WHERE id = 1672;

# Join Section
SELECT 
    shows_table.name,  venues_table.name, venues_table.neighborhood 
FROM 
    shows_table
INNER JOIN
	venues_table     
ON
    shows_table.venue_id=venues_table.id
WHERE 
	venues_table.name = 'The Grisly Pear';

# Update Section
UPDATE shows_table  
SET 
    venue_id = 125
WHERE
    venue_id = 124;
    
ALTER TABLE venues_table MODIFY latitude DECIMAL(10,8);


# Insert Section
INSERT INTO comedians_table (first_name, last_name) VALUES ('Mackenzie', 'Jaquish');
INSERT INTO show_comedians_table (s_id, c_id) VALUES (1755,1508);
