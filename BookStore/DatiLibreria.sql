-- --------------------------------------------------------
-- Host:                         127.0.0.1
-- Versione server:              10.4.28-MariaDB - Source distribution
-- S.O. server:                  osx10.10
-- HeidiSQL Versione:            12.11.0.7065
-- --------------------------------------------------------

/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET NAMES utf8 */;
/*!50503 SET NAMES utf8mb4 */;
/*!40103 SET @OLD_TIME_ZONE=@@TIME_ZONE */;
/*!40103 SET TIME_ZONE='+00:00' */;
/*!40014 SET @OLD_FOREIGN_KEY_CHECKS=@@FOREIGN_KEY_CHECKS, FOREIGN_KEY_CHECKS=0 */;
/*!40101 SET @OLD_SQL_MODE=@@SQL_MODE, SQL_MODE='NO_AUTO_VALUE_ON_ZERO' */;
/*!40111 SET @OLD_SQL_NOTES=@@SQL_NOTES, SQL_NOTES=0 */;

-- Dump della struttura di tabella libreria.book_club
CREATE TABLE IF NOT EXISTS `book_club` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `libro_id` int(11) NOT NULL,
  `data_incontro` date DEFAULT NULL,
  `orario` time DEFAULT NULL,
  `luogo` varchar(255) DEFAULT NULL,
  PRIMARY KEY (`id`),
  KEY `libro_id` (`libro_id`),
  CONSTRAINT `book_club_ibfk_1` FOREIGN KEY (`libro_id`) REFERENCES `libri` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=4 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- Dump dei dati della tabella libreria.book_club: ~1 rows (circa)
DELETE FROM `book_club`;
INSERT INTO `book_club` (`id`, `libro_id`, `data_incontro`, `orario`, `luogo`) VALUES
	(3, 5, '2026-07-15', '18:30:00', 'Libreria Centrale');

-- Dump della struttura di tabella libreria.carousel_home
CREATE TABLE IF NOT EXISTS `carousel_home` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `libro_id` int(11) DEFAULT NULL,
  `ordine_visualizzazione` int(11) DEFAULT NULL,
  PRIMARY KEY (`id`),
  KEY `libro_id` (`libro_id`),
  CONSTRAINT `carousel_home_ibfk_1` FOREIGN KEY (`libro_id`) REFERENCES `libri` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=7 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- Dump dei dati della tabella libreria.carousel_home: ~5 rows (circa)
DELETE FROM `carousel_home`;
INSERT INTO `carousel_home` (`id`, `libro_id`, `ordine_visualizzazione`) VALUES
	(1, 13, 1),
	(3, 11, 2),
	(4, 12, 3),
	(5, 10, 4),
	(6, 14, 5);

-- Dump della struttura di tabella libreria.eventi
CREATE TABLE IF NOT EXISTS `eventi` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `titolo` varchar(25) DEFAULT NULL,
  `descrizione` text DEFAULT NULL,
  `data_evento` date DEFAULT NULL,
  `immagine` varchar(255) DEFAULT NULL,
  `luogo` varchar(255) DEFAULT NULL,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=8 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- Dump dei dati della tabella libreria.eventi: ~5 rows (circa)
DELETE FROM `eventi`;
INSERT INTO `eventi` (`id`, `titolo`, `descrizione`, `data_evento`, `immagine`, `luogo`) VALUES
	(3, 'Notte tra le Pagine', 'Un evento serale dedicato agli amanti della lettura. I partecipanti possono condividere il proprio libro preferito, ascoltare letture ad alta voce e confrontarsi con altri lettori in un\'atmosfera accogliente e informale.', '2026-07-11', '/static/uploads/bookstore1.jpg', 'Sala Lettura'),
	(4, 'Mistero nella Libreria', 'Una serata a tema giallo e noir in cui i partecipanti devono risolvere un caso attraverso indizi nascosti tra gli scaffali. Un\'attività coinvolgente che unisce lettura, gioco e collaborazione.', '2026-06-26', '/static/uploads/bookstore1.jpg', 'Sala Lettura'),
	(5, 'Incontro con l\'Autore', 'Un appuntamento speciale durante il quale uno scrittore presenta la propria opera, racconta il processo creativo e risponde alle domande del pubblico. L\'evento si conclude con una sessione di firme e fotografie.', '2026-07-03', '/static/uploads/bookstore1.jpg', 'Sala Lettura'),
	(6, 'Festival Mondi Fantastici', 'Un evento dedicato agli appassionati di fantasy e fantascienza. Include letture tematiche, quiz letterari, discussioni sui grandi classici del genere e attività creative ispirate ai mondi immaginari dei libri.', '2026-07-03', '/static/uploads/bookstore1.jpg', 'Sala Lettura'),
	(7, 'MySQL e Database', 'ndakjasbfhjdlasdjfhbcnsadlkjbhckasdjhcfbajsdbfdsafj dsacsadfhcjbalsdfc', '2026-07-31', '/static/uploads/a_collection_of_five_cinematic_action_movie_poster.png', 'Libreria "Leggi&Rimani"');

-- Dump della struttura di tabella libreria.ingressi
CREATE TABLE IF NOT EXISTS `ingressi` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `data_ingresso` date DEFAULT NULL,
  `numero_clienti` int(11) DEFAULT NULL,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=32 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- Dump dei dati della tabella libreria.ingressi: ~31 rows (circa)
DELETE FROM `ingressi`;
INSERT INTO `ingressi` (`id`, `data_ingresso`, `numero_clienti`) VALUES
	(1, '2026-05-01', 112),
	(2, '2026-05-02', 128),
	(3, '2026-05-03', 54),
	(4, '2026-05-04', 63),
	(5, '2026-05-05', 58),
	(6, '2026-05-06', 66),
	(7, '2026-05-07', 72),
	(8, '2026-05-08', 105),
	(9, '2026-05-09', 121),
	(10, '2026-05-10', 49),
	(11, '2026-05-11', 61),
	(12, '2026-05-12', 57),
	(13, '2026-05-13', 69),
	(14, '2026-05-14', 74),
	(15, '2026-05-15', 110),
	(16, '2026-05-16', 126),
	(17, '2026-05-17', 52),
	(18, '2026-05-18', 64),
	(19, '2026-05-19', 60),
	(20, '2026-05-20', 71),
	(21, '2026-05-21', 76),
	(22, '2026-05-22', 118),
	(23, '2026-05-23', 132),
	(24, '2026-05-24', 56),
	(25, '2026-05-25', 67),
	(26, '2026-05-26', 62),
	(27, '2026-05-27', 73),
	(28, '2026-05-28', 79),
	(29, '2026-05-29', 124),
	(30, '2026-05-30', 138),
	(31, '2026-05-31', 58);

-- Dump della struttura di tabella libreria.libri
CREATE TABLE IF NOT EXISTS `libri` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `titolo` varchar(255) DEFAULT NULL,
  `autore` varchar(255) DEFAULT NULL,
  `genere` varchar(255) DEFAULT NULL,
  `descrizione` text DEFAULT NULL,
  `copertina` varchar(255) DEFAULT NULL,
  `prezzo` decimal(10,2) NOT NULL DEFAULT 0.00,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=26 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- Dump dei dati della tabella libreria.libri: ~21 rows (circa)
DELETE FROM `libri`;
INSERT INTO `libri` (`id`, `titolo`, `autore`, `genere`, `descrizione`, `copertina`, `prezzo`) VALUES
	(5, 'Orgoglio e Pregiudizio', 'Jane Austen', 'Romanzo', 'Una giovane donna intelligente affronta pregiudizi sociali e sentimentali nell\'Inghilterra dell\'Ottocento.', '/static/uploads/a_collection_of_80_movie_posters_is_arranged_in_te.png', 0.75),
	(6, 'Il grande Gatsby', 'F. Scott Fitzgerald', 'Romanzo', 'Una storia di amore, ambizione e illusioni nell\'America degli anni Venti.', '', 0.00),
	(7, 'Norwegian Wood', 'Haruki Murakami', 'Romanzo', 'Un racconto malinconico sulla giovinezza, l\'amore e la perdita.', '', 0.00),
	(8, 'Il cacciatore di Aquiloni', 'Khaled Hosseini', 'Romanzo', 'L\'amicizia tra due ragazzi viene messa alla prova dagli eventi storici dell\'Afghanistan.', '', 0.00),
	(9, '1984', 'George Orwell', 'Romanzo', 'In una società totalitaria, un uomo cerca di ribellarsi al controllo assoluto dello Stato.', '', 0.00),
	(10, 'Il Signore degli Anelli', 'J.R.R. Tolkien', 'Fantasy', 'Un ragazzo scopre di essere un mago e inizia la sua avventura in una scuola di magia.', '', 0.00),
	(11, 'Eragon', 'Chistopher Paolini', 'Fantasy', 'Un giovane trova un uovo di drago e viene coinvolto in una lotta contro un tiranno.', '/static/uploads/a_collection_of_five_cinematic_action_movie_poster.png', 19.99),
	(12, 'Le cronache di Narnia', 'C.S. Lewis', 'Fantasy', 'Alcuni ragazzi scoprono un mondo magico abitato da creature straordinarie.', '', 0.00),
	(13, 'Mistbord', 'Brandon Sanderson', 'Fantasy', 'In un impero oppresso, una giovane ladra scopre poteri capaci di cambiare il destino del mondo.', '', 0.00),
	(14, 'Le Cronache del Mondo Emerso', 'Licia Troisi', 'Fantasy', 'Una ragazza, metà elfo, scopre di essere l\'ultima del suo popolo. E deve vendicarlo.', '', 0.00),
	(15, 'Assassinio sull\'Orient-Express', 'Agatha Christie', 'Giallo', 'Un celebre detective indaga su un omicidio avvenuto durante un viaggio in treno.', '', 0.00),
	(16, 'Dieci Piccoli Indiani', 'Agatha Christie', 'Giallo', 'Dieci persone isolate su un\'isola vengono coinvolte in una serie di misteriose morti.', '', 0.00),
	(17, 'Il nome della Rosa', 'Umberto Eco', 'Giallo', 'Un frate indaga su strani delitti all\'interno di un monastero medievale.', '', 0.00),
	(18, 'La ragazza sul treno', 'Paula Hawkins', 'Giallo', 'Una donna assiste a un evento sospetto che la trascina in una complessa indagine.', '', 0.00),
	(19, 'Shining', 'Stephen King', 'Giallo', 'Un hotel isolato influenza lentamente la mente di un uomo fino alla follia.', '', 0.00),
	(20, 'Dracula', 'Bram Stoker', 'Horror', 'Un antico vampiro minaccia la vita di un gruppo di persone nell\'Europa del XIX secolo.', '', 0.00),
	(21, 'Frankenstein', 'Mary Shelly', 'Horror', 'Uno scienziato crea una creatura che sfugge al suo controllo.', '', 0.00),
	(22, 'It', 'Stephen King', 'Horror', 'Un gruppo di amici affronta una misteriosa entità che assume la forma delle loro paure.', '', 0.00),
	(23, 'Il grande Sonno', 'Raymond Chandler', 'Noir', 'Un investigatore privato si ritrova coinvolto in una rete di ricatti ed omicidi', '', 0.00),
	(24, 'Il falcone maltese', 'Dashiell Hammett', 'Noir', 'La ricerca di una preziosa statuetta conduce a tradimenti, avidità e delitti.', '', 0.00),
	(25, 'CILIEGIO', 'Adele', 'Fantasy', 'kldnfaslkjfadsfads.nf ladsfasdf', '', 0.00);

-- Dump della struttura di tabella libreria.libro_del_mese
CREATE TABLE IF NOT EXISTS `libro_del_mese` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `libro_id` int(11) DEFAULT NULL,
  `mese` int(11) DEFAULT NULL,
  `anno` int(11) DEFAULT NULL,
  PRIMARY KEY (`id`),
  KEY `libro_id` (`libro_id`),
  CONSTRAINT `libro_del_mese_ibfk_1` FOREIGN KEY (`libro_id`) REFERENCES `libri` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- Dump dei dati della tabella libreria.libro_del_mese: ~0 rows (circa)
DELETE FROM `libro_del_mese`;

-- Dump della struttura di tabella libreria.nuove_uscite
CREATE TABLE IF NOT EXISTS `nuove_uscite` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `libro_id` int(11) DEFAULT NULL,
  PRIMARY KEY (`id`),
  KEY `libro_id` (`libro_id`),
  CONSTRAINT `nuove_uscite_ibfk_1` FOREIGN KEY (`libro_id`) REFERENCES `libri` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- Dump dei dati della tabella libreria.nuove_uscite: ~0 rows (circa)
DELETE FROM `nuove_uscite`;

-- Dump della struttura di tabella libreria.richieste_contatto
CREATE TABLE IF NOT EXISTS `richieste_contatto` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `nome` varchar(100) DEFAULT NULL,
  `email` varchar(255) DEFAULT NULL,
  `telefono` varchar(50) DEFAULT NULL,
  `tipo_richiesta` varchar(100) DEFAULT NULL,
  `messaggio` text DEFAULT NULL,
  `data_richiesta` datetime DEFAULT NULL,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=2 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- Dump dei dati della tabella libreria.richieste_contatto: ~1 rows (circa)
DELETE FROM `richieste_contatto`;
INSERT INTO `richieste_contatto` (`id`, `nome`, `email`, `telefono`, `tipo_richiesta`, `messaggio`, `data_richiesta`) VALUES
	(1, 'Michelangelo Agasucci', 'michelangelo.agasucci@gmail.com', '3484080764', 'Evento Privato', 'skdjlsanfjbasdfkaksdf', '2026-06-23 21:53:49');

-- Dump della struttura di tabella libreria.utenti
CREATE TABLE IF NOT EXISTS `utenti` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `nome` varchar(25) DEFAULT NULL,
  `password` varchar(50) DEFAULT NULL,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=2 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- Dump dei dati della tabella libreria.utenti: ~0 rows (circa)
DELETE FROM `utenti`;
INSERT INTO `utenti` (`id`, `nome`, `password`) VALUES
	(1, 'admin', 'AdminPass123!');

-- Dump della struttura di tabella libreria.vendite
CREATE TABLE IF NOT EXISTS `vendite` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `libro_id` int(11) DEFAULT NULL,
  `quantita` int(11) DEFAULT NULL,
  `data_vendita` date DEFAULT NULL,
  `prezzo_unitario` decimal(10,2) DEFAULT NULL,
  PRIMARY KEY (`id`),
  KEY `libro_id` (`libro_id`),
  CONSTRAINT `vendite_ibfk_1` FOREIGN KEY (`libro_id`) REFERENCES `libri` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=96 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- Dump dei dati della tabella libreria.vendite: ~95 rows (circa)
DELETE FROM `vendite`;
INSERT INTO `vendite` (`id`, `libro_id`, `quantita`, `data_vendita`, `prezzo_unitario`) VALUES
	(1, 10, 3, '2026-05-01', 22.90),
	(2, 11, 2, '2026-05-01', 19.90),
	(3, 5, 1, '2026-05-01', 14.90),
	(4, 15, 1, '2026-05-01', 16.90),
	(5, 10, 4, '2026-05-02', 22.90),
	(6, 9, 2, '2026-05-02', 18.90),
	(7, 12, 1, '2026-05-02', 17.90),
	(8, 18, 1, '2026-05-02', 15.90),
	(9, 11, 3, '2026-05-03', 19.90),
	(10, 7, 2, '2026-05-03', 16.90),
	(11, 14, 1, '2026-05-03', 18.90),
	(12, 10, 2, '2026-05-04', 22.90),
	(13, 13, 2, '2026-05-04', 19.90),
	(14, 20, 1, '2026-05-04', 14.90),
	(15, 11, 5, '2026-05-05', 19.90),
	(16, 6, 2, '2026-05-05', 15.90),
	(17, 16, 1, '2026-05-05', 17.90),
	(18, 10, 3, '2026-05-06', 22.90),
	(19, 17, 2, '2026-05-06', 18.90),
	(20, 23, 1, '2026-05-06', 13.90),
	(21, 11, 3, '2026-05-07', 19.90),
	(22, 8, 2, '2026-05-07', 18.90),
	(23, 24, 1, '2026-05-07', 13.90),
	(24, 10, 4, '2026-05-08', 22.90),
	(25, 15, 2, '2026-05-08', 16.90),
	(26, 19, 1, '2026-05-08', 16.90),
	(27, 11, 4, '2026-05-09', 19.90),
	(28, 12, 2, '2026-05-09', 17.90),
	(29, 21, 1, '2026-05-09', 15.90),
	(30, 10, 2, '2026-05-10', 22.90),
	(31, 5, 2, '2026-05-10', 14.90),
	(32, 18, 1, '2026-05-10', 15.90),
	(33, 11, 4, '2026-05-11', 19.90),
	(34, 17, 2, '2026-05-11', 18.90),
	(35, 5, 1, '2026-05-11', 14.90),
	(36, 10, 3, '2026-05-12', 22.90),
	(37, 15, 2, '2026-05-12', 16.90),
	(38, 20, 1, '2026-05-12', 14.90),
	(39, 11, 5, '2026-05-13', 19.90),
	(40, 6, 2, '2026-05-13', 15.90),
	(41, 21, 1, '2026-05-13', 15.90),
	(42, 10, 3, '2026-05-14', 22.90),
	(43, 16, 2, '2026-05-14', 17.90),
	(44, 23, 1, '2026-05-14', 13.90),
	(45, 11, 6, '2026-05-15', 19.90),
	(46, 18, 2, '2026-05-15', 15.90),
	(47, 7, 1, '2026-05-15', 16.90),
	(48, 10, 4, '2026-05-16', 22.90),
	(49, 13, 2, '2026-05-16', 19.90),
	(50, 22, 1, '2026-05-16', 18.90),
	(51, 11, 3, '2026-05-17', 19.90),
	(52, 17, 2, '2026-05-17', 18.90),
	(53, 24, 1, '2026-05-17', 13.90),
	(54, 10, 4, '2026-05-18', 22.90),
	(55, 12, 2, '2026-05-18', 17.90),
	(56, 19, 1, '2026-05-18', 16.90),
	(57, 11, 5, '2026-05-19', 19.90),
	(58, 15, 2, '2026-05-19', 16.90),
	(59, 8, 1, '2026-05-19', 18.90),
	(60, 10, 3, '2026-05-20', 22.90),
	(61, 16, 2, '2026-05-20', 17.90),
	(62, 20, 1, '2026-05-20', 14.90),
	(63, 11, 4, '2026-05-21', 19.90),
	(64, 17, 2, '2026-05-21', 18.90),
	(65, 5, 1, '2026-05-21', 14.90),
	(66, 10, 5, '2026-05-22', 22.90),
	(67, 18, 2, '2026-05-22', 15.90),
	(68, 21, 1, '2026-05-22', 15.90),
	(69, 11, 6, '2026-05-23', 19.90),
	(70, 15, 3, '2026-05-23', 16.90),
	(71, 19, 1, '2026-05-23', 16.90),
	(72, 10, 4, '2026-05-24', 22.90),
	(73, 13, 2, '2026-05-24', 19.90),
	(74, 23, 1, '2026-05-24', 13.90),
	(75, 11, 5, '2026-05-25', 19.90),
	(76, 12, 2, '2026-05-25', 17.90),
	(77, 20, 1, '2026-05-25', 14.90),
	(78, 10, 3, '2026-05-26', 22.90),
	(79, 16, 2, '2026-05-26', 17.90),
	(80, 24, 1, '2026-05-26', 13.90),
	(81, 11, 4, '2026-05-27', 19.90),
	(82, 17, 2, '2026-05-27', 18.90),
	(83, 22, 1, '2026-05-27', 18.90),
	(84, 10, 5, '2026-05-28', 22.90),
	(85, 18, 2, '2026-05-28', 15.90),
	(86, 6, 1, '2026-05-28', 15.90),
	(87, 11, 7, '2026-05-29', 19.90),
	(88, 15, 3, '2026-05-29', 16.90),
	(89, 7, 1, '2026-05-29', 16.90),
	(90, 10, 6, '2026-05-30', 22.90),
	(91, 13, 2, '2026-05-30', 19.90),
	(92, 21, 1, '2026-05-30', 15.90),
	(93, 11, 5, '2026-05-31', 19.90),
	(94, 17, 2, '2026-05-31', 18.90),
	(95, 19, 1, '2026-05-31', 16.90);

-- Dump della struttura di tabella libreria.workshop
CREATE TABLE IF NOT EXISTS `workshop` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `titolo` varchar(50) DEFAULT NULL,
  `descrizione` text DEFAULT NULL,
  `data_workshop` date DEFAULT NULL,
  `luogo` varchar(255) DEFAULT NULL,
  `immagine` varchar(255) DEFAULT NULL,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=7 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- Dump dei dati della tabella libreria.workshop: ~3 rows (circa)
DELETE FROM `workshop`;
INSERT INTO `workshop` (`id`, `titolo`, `descrizione`, `data_workshop`, `luogo`, `immagine`) VALUES
	(3, 'Scrivere Storie', 'Workshop settimanale di scrittura creativa che aiuta i partecipanti a sviluppare personaggi, trame e dialoghi efficaci. Ideale sia per principianti sia per chi desidera migliorare le proprie capacità narrative.', '2026-07-10', 'Sala Lettura', ''),
	(4, 'Club del Libro', 'Un laboratorio permanente dedicato all\'analisi e alla comprensione dei testi. I partecipanti imparano a interpretare temi, simboli e stili narrativi attraverso la lettura condivisa di opere selezionate.\r\nAppuntamento fisso ogni domenica, alle 18:00', '2026-06-28', 'Sala Lettura', ''),
	(5, 'Costruire Mondi ', 'Workshop dedicato alla creazione di ambientazioni fantasy e fantascientifiche. I partecipanti esplorano tecniche di worldbuilding, progettando culture, luoghi e sistemi narrativi originali.', '2026-07-09', 'Sala Lettura', ''),
	(6, 'Dalla Pagina alla Voce', 'Un percorso pratico di lettura espressiva e public speaking. Attraverso esercizi e attività guidate, i partecipanti imparano a interpretare testi e a coinvolgere il pubblico durante presentazioni e letture ad alta voce.', '2026-07-10', 'Sala Lettura', '');

/*!40103 SET TIME_ZONE=IFNULL(@OLD_TIME_ZONE, 'system') */;
/*!40101 SET SQL_MODE=IFNULL(@OLD_SQL_MODE, '') */;
/*!40014 SET FOREIGN_KEY_CHECKS=IFNULL(@OLD_FOREIGN_KEY_CHECKS, 1) */;
/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40111 SET SQL_NOTES=IFNULL(@OLD_SQL_NOTES, 1) */;
