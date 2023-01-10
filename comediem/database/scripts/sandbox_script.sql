desc shows_table ;
desc lineup_comedians_table  ;
DESC show_comedians_table;
DESC venues_table ;

SELECT COUNT(*) FROM venues_table WHERE name = 'BKLYN Comedy Club';
SELECT COUNT(*) FROM venues_table WHERE name = 'BKLYN Comedy Club';
SELECT COUNT(*) FROM comedians_table WHERE first_name = "Rusat" AND last_name = "Agayev";

SELECT * FROM shows_table;
SELECT * FROM venues_table;
SELECT * FROM comedians_table;
SELECT * FROM show_comedians_table;

DELETE FROM shows_table WHERE id = 442;
DELETE FROM show_comedians_table WHERE s_id = 442;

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

SELECT * FROM venues_table WHERE name LIKE "%Gaf%";

SELECT * FROM comedians_table WHERE last_name  = 'Foley';

INSERT INTO show_comedians_table  (s_id, c_id) VALUES (14, 62);

UPDATE venues_table  
SET 
    name  = 'The Juke Bar'
WHERE
    name = 'Juke Bar';
    
ALTER TABLE venues_table MODIFY latitude DECIMAL(10,8);

UPDATE comedians_table  
SET 
	last_name = 'Mack'
WHERE 
	id = 240;

SELECT * FROM comedians_table WHERE first_name LIKE '%Clyde%';
SELECT * FROM venues_table WHERE name LIKE "%Mari%";

