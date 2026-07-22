/*M!999999\- enable the sandbox mode */ 
-- MariaDB dump 10.19  Distrib 10.6.23-MariaDB, for debian-linux-gnu (x86_64)
--
-- Host: localhost    Database: jars_portal
-- ------------------------------------------------------
-- Server version	10.6.23-MariaDB-0ubuntu0.22.04.1

/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;
/*!40103 SET @OLD_TIME_ZONE=@@TIME_ZONE */;
/*!40103 SET TIME_ZONE='+00:00' */;
/*!40014 SET @OLD_UNIQUE_CHECKS=@@UNIQUE_CHECKS, UNIQUE_CHECKS=0 */;
/*!40014 SET @OLD_FOREIGN_KEY_CHECKS=@@FOREIGN_KEY_CHECKS, FOREIGN_KEY_CHECKS=0 */;
/*!40101 SET @OLD_SQL_MODE=@@SQL_MODE, SQL_MODE='NO_AUTO_VALUE_ON_ZERO' */;
/*!40111 SET @OLD_SQL_NOTES=@@SQL_NOTES, SQL_NOTES=0 */;

--
-- Table structure for table `departments`
--

DROP TABLE IF EXISTS `departments`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8mb4 */;
CREATE TABLE `departments` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `name` varchar(255) NOT NULL,
  `clickup_option_id` varchar(100) DEFAULT NULL,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=15 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `departments`
--

LOCK TABLES `departments` WRITE;
/*!40000 ALTER TABLE `departments` DISABLE KEYS */;
INSERT INTO `departments` VALUES (1,'Accounting','0bcdb202-41dd-4ef7-9bf1-a71d53aee327'),(2,'Compliance','c94c67f0-36b8-4401-94ab-f01d129b604c'),(3,'Customer Success','842b362d-da06-45ef-b28d-6cb88a046cdc'),(4,'Delivery & Dispatch','839bd929-dcb3-4fdc-9ff9-c57076b92727'),(5,'Human Resources','8bca92a5-58fd-474b-9039-d950dce161bc'),(6,'Information Technology','b162006e-a2a8-4cf2-bfed-17a28f054193'),(7,'Maintenance','d118a819-befc-43e4-b055-426b895cb1c2'),(8,'Marketing','88f5d9bd-136f-491a-a3c8-fafdd30704e8'),(9,'Ownership','0f1ac100-b19d-4dae-8294-9b92efdb4b09'),(10,'Procurement','626332f2-44d2-4011-857c-784218618a5d'),(11,'Retail Operations','a66e6e12-f6a6-41d8-8f3e-3742694dccda'),(12,'Sales','2fa7d64e-d44d-419c-ab3f-5e7dbfd5061b'),(13,'Vertical Operations','5852a45e-c7cc-457b-a50d-f822fd2b84fa');
/*!40000 ALTER TABLE `departments` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `employees`
--

DROP TABLE IF EXISTS `employees`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8mb4 */;
CREATE TABLE `employees` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `given_name` varchar(100) NOT NULL,
  `surname` varchar(100) NOT NULL,
  `nickname` varchar(100) DEFAULT NULL,
  `user_principal_name` varchar(255) DEFAULT NULL,
  `personal_email` varchar(255) DEFAULT NULL,
  `personal_phone` varchar(50) DEFAULT NULL,
  `has_fa_card` tinyint(1) DEFAULT 0,
  `created_at` timestamp NOT NULL DEFAULT current_timestamp(),
  `updated_at` timestamp NOT NULL DEFAULT current_timestamp() ON UPDATE current_timestamp(),
  `is_active` tinyint(1) DEFAULT 1,
  `fa_card_date` date DEFAULT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `user_principal_name` (`user_principal_name`)
) ENGINE=InnoDB AUTO_INCREMENT=18 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `employees`
--

LOCK TABLES `employees` WRITE;
/*!40000 ALTER TABLE `employees` DISABLE KEYS */;
INSERT INTO `employees` VALUES (1,'onboard','tester',NULL,NULL,'info@a-webco.net','999-999-9999',1,'2026-06-23 17:14:53','2026-06-23 18:16:18',0,NULL),(2,'onboard','tester',NULL,NULL,'info@a-webco.net','999-999-9999',1,'2026-06-23 17:22:47','2026-06-23 18:16:23',0,NULL),(3,'onboard','tester',NULL,NULL,'info@a-webco.net','999-999-9999',1,'2026-06-23 17:23:49','2026-06-23 18:16:33',0,NULL),(4,'onboard','tester',NULL,NULL,'info@a-webco.net','999-999-9999',1,'2026-06-23 17:29:28','2026-06-23 18:16:36',0,NULL),(5,'onboard','tester',NULL,'onboard.tester@jarscannabis.com','info@a-webco.net','999-999-9999',1,'2026-06-23 17:46:50','2026-06-23 18:13:03',0,NULL),(6,'onboard','tester2',NULL,'onboard.tester2@jarscannabis.com','info@a-webco.net','999-999-9999',1,'2026-06-23 17:50:10','2026-06-26 00:19:25',0,NULL),(7,'onboard','tester3',NULL,'onboard.tester3@jarscannabis.com','info@a-webco2.net','248-877-8775',1,'2026-06-23 17:54:25','2026-06-23 18:08:08',0,NULL),(8,'onboard','testing5',NULL,'onboard.testing5@jarscannabis.com','info@a-webco.net','248-999-9999',1,'2026-06-24 22:37:01','2026-06-25 00:10:22',0,NULL),(9,'Alexander','Test',NULL,'alexander.test@jarscannabis.com','atester@gmail.com','555-555-5555',1,'2026-06-24 23:59:57','2026-06-25 00:10:37',0,NULL),(10,'Onboard','Newtest',NULL,NULL,'info@awebllc.com','222-222-2222',1,'2026-06-25 22:52:08','2026-06-26 00:18:51',0,NULL),(11,'Jerold','Tester',NULL,NULL,'jd@awebllc.com','999-999-9999',0,'2026-06-25 22:57:46','2026-06-26 00:18:30',0,'2026-06-26'),(12,'Jerold2','TESTING5',NULL,NULL,'info@a-webco.net','939-999-9999',1,'2026-06-25 23:11:29','2026-06-26 00:18:02',0,NULL),(13,'Jerold','TESTING 10',NULL,'jerold.testing10@jarscannabis.com','info@a-webco.net','293-939-9393',1,'2026-06-25 23:15:30','2026-06-26 00:17:29',0,NULL),(15,'TRUE_TEST','TESTER10',NULL,'truetest.tester10@jarscannabis.com','info@vegasunlocked.com','222-233-3329',1,'2026-06-25 23:26:14','2026-06-25 23:27:34',0,NULL),(16,'TEST101','TEST1011',NULL,'test101.test1011@jarscannabis.com','test@testerrrrr.com','939-939-9393',0,'2026-06-25 23:47:30','2026-06-26 00:05:17',0,'2026-06-27'),(17,'jerold','testing500',NULL,'jerold.testing500@jarscannabis.com','info@a-webco.net','393-939-9393',0,'2026-06-26 00:27:52','2026-06-26 00:28:20',1,'2026-06-30');
/*!40000 ALTER TABLE `employees` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `employment_details`
--

DROP TABLE IF EXISTS `employment_details`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8mb4 */;
CREATE TABLE `employment_details` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `employee_id` int(11) NOT NULL,
  `state` varchar(50) DEFAULT NULL,
  `office` varchar(100) DEFAULT NULL,
  `department` varchar(100) DEFAULT NULL,
  `job_title` varchar(100) DEFAULT NULL,
  `start_date` date DEFAULT NULL,
  `offboard_date` date DEFAULT NULL,
  `is_active` tinyint(1) DEFAULT 1,
  `created_at` timestamp NOT NULL DEFAULT current_timestamp(),
  `updated_at` timestamp NOT NULL DEFAULT current_timestamp() ON UPDATE current_timestamp(),
  `role_id` int(11) DEFAULT NULL,
  `department_id` int(11) DEFAULT NULL,
  PRIMARY KEY (`id`),
  KEY `employee_id` (`employee_id`),
  KEY `fk_emp_role` (`role_id`),
  CONSTRAINT `employment_details_ibfk_1` FOREIGN KEY (`employee_id`) REFERENCES `employees` (`id`) ON DELETE CASCADE,
  CONSTRAINT `fk_emp_role` FOREIGN KEY (`role_id`) REFERENCES `roles` (`id`) ON DELETE SET NULL
) ENGINE=InnoDB AUTO_INCREMENT=17 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `employment_details`
--

LOCK TABLES `employment_details` WRITE;
/*!40000 ALTER TABLE `employment_details` DISABLE KEYS */;
INSERT INTO `employment_details` VALUES (1,1,'AZ','JARS Corporate','Delivery & Dispatch','Dispatcher','2026-06-30',NULL,1,'2026-06-23 17:14:53','2026-06-23 17:14:53',2,NULL),(2,2,'AZ','JARS Corporate','Delivery & Dispatch','Dispatcher','2026-06-30',NULL,1,'2026-06-23 17:22:47','2026-06-23 17:22:47',2,NULL),(3,3,'AZ','JARS Corporate','Delivery & Dispatch','Dispatcher','2026-06-30',NULL,1,'2026-06-23 17:23:49','2026-06-23 17:23:49',2,NULL),(4,4,'AZ','JARS Corporate','Delivery & Dispatch','Dispatcher','2026-06-30',NULL,1,'2026-06-23 17:29:28','2026-06-23 17:29:28',2,NULL),(5,5,'AZ','JARS Corporate','Delivery & Dispatch','Dispatcher','2026-06-30',NULL,1,'2026-06-23 17:46:50','2026-06-23 17:46:50',2,NULL),(6,6,'AZ','JARS Corporate','Delivery & Dispatch','Dispatcher','2026-06-30',NULL,1,'2026-06-23 17:50:10','2026-06-23 17:50:10',2,NULL),(7,7,'AZ','JARS Corporate','Retail Operations','Sales Associate','2026-06-23',NULL,1,'2026-06-23 17:54:25','2026-06-23 17:54:25',4,NULL),(8,8,'AZ','JARS Corporate','Delivery & Dispatch','Accounting Associate','2026-06-24',NULL,1,'2026-06-24 22:37:01','2026-06-24 22:37:01',6,NULL),(9,9,'AZ','JARS Cave Creek','Marketing','District 1 Retail Manager','2026-06-24',NULL,1,'2026-06-24 23:59:57','2026-06-24 23:59:57',27,NULL),(10,10,'AZ','JARS Arcadia','Procurement','Dispatcher','2026-06-25',NULL,1,'2026-06-25 22:52:08','2026-06-25 22:52:08',2,NULL),(11,11,'AZ','JARS Corporate','Information Technology','Helpdesk Technician','2026-06-25',NULL,1,'2026-06-25 22:57:46','2026-06-25 22:57:46',36,NULL),(12,12,'AZ','JARS Corporate','Delivery & Dispatch','Dispatcher','2026-06-27',NULL,1,'2026-06-25 23:11:29','2026-06-25 23:11:29',2,NULL),(13,13,'AZ','JARS Corporate','Delivery & Dispatch','Dispatcher','2026-06-25',NULL,1,'2026-06-25 23:15:30','2026-06-25 23:15:30',2,NULL),(14,15,'AZ','JARS Arcadia','Delivery & Dispatch','Dispatcher','2026-07-01',NULL,1,'2026-06-25 23:26:14','2026-06-25 23:26:14',2,NULL),(15,16,'AZ','JARS Corporate','Delivery & Dispatch','Dispatcher','2026-06-25',NULL,1,'2026-06-25 23:47:30','2026-06-25 23:47:30',2,NULL),(16,17,'AZ','JARS Corporate','Delivery & Dispatch','Dispatcher','2026-06-25',NULL,1,'2026-06-26 00:27:52','2026-06-26 18:50:09',2,NULL);
/*!40000 ALTER TABLE `employment_details` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `form_submissions`
--

DROP TABLE IF EXISTS `form_submissions`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8mb4 */;
CREATE TABLE `form_submissions` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `employee_id` int(11) DEFAULT NULL,
  `requester_name` varchar(100) DEFAULT NULL,
  `requester_upn` varchar(255) DEFAULT NULL,
  `action_type` enum('onboard','offboard','change') NOT NULL,
  `raw_payload` longtext CHARACTER SET utf8mb4 COLLATE utf8mb4_bin NOT NULL CHECK (json_valid(`raw_payload`)),
  `submitted_at` timestamp NOT NULL DEFAULT current_timestamp(),
  PRIMARY KEY (`id`),
  KEY `employee_id` (`employee_id`),
  CONSTRAINT `form_submissions_ibfk_1` FOREIGN KEY (`employee_id`) REFERENCES `employees` (`id`) ON DELETE SET NULL
) ENGINE=InnoDB AUTO_INCREMENT=40 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `form_submissions`
--

LOCK TABLES `form_submissions` WRITE;
/*!40000 ALTER TABLE `form_submissions` DISABLE KEYS */;
INSERT INTO `form_submissions` VALUES (1,1,'Jerold Dodds','Jerold.Dodds@jarscannabis.com','onboard','{\"firstName\": \"onboard\", \"lastName\": \"tester\", \"personalEmail\": \"info@a-webco.net\", \"phone\": \"999-999-9999\", \"state\": \"AZ\", \"office\": \"JARS Corporate\", \"department\": \"Delivery & Dispatch\", \"jobTitle\": \"Dispatcher\", \"roleId\": \"2\", \"startDate\": \"2026-06-30\", \"hasFaCard\": true}','2026-06-23 17:14:53'),(2,2,'Jerold Dodds','Jerold.Dodds@jarscannabis.com','onboard','{\"firstName\": \"onboard\", \"lastName\": \"tester\", \"personalEmail\": \"info@a-webco.net\", \"phone\": \"999-999-9999\", \"state\": \"AZ\", \"office\": \"JARS Corporate\", \"department\": \"Delivery & Dispatch\", \"jobTitle\": \"Dispatcher\", \"roleId\": \"2\", \"startDate\": \"2026-06-30\", \"hasFaCard\": true}','2026-06-23 17:22:47'),(3,3,'Jerold Dodds','Jerold.Dodds@jarscannabis.com','onboard','{\"firstName\": \"onboard\", \"lastName\": \"tester\", \"personalEmail\": \"info@a-webco.net\", \"phone\": \"999-999-9999\", \"state\": \"AZ\", \"office\": \"JARS Corporate\", \"department\": \"Delivery & Dispatch\", \"jobTitle\": \"Dispatcher\", \"roleId\": \"2\", \"startDate\": \"2026-06-30\", \"hasFaCard\": true}','2026-06-23 17:23:49'),(4,4,'Jerold Dodds','Jerold.Dodds@jarscannabis.com','onboard','{\"firstName\": \"onboard\", \"lastName\": \"tester\", \"personalEmail\": \"info@a-webco.net\", \"phone\": \"999-999-9999\", \"state\": \"AZ\", \"office\": \"JARS Corporate\", \"department\": \"Delivery & Dispatch\", \"jobTitle\": \"Dispatcher\", \"roleId\": \"2\", \"startDate\": \"2026-06-30\", \"hasFaCard\": true}','2026-06-23 17:29:28'),(5,5,'Jerold Dodds','Jerold.Dodds@jarscannabis.com','onboard','{\"firstName\": \"onboard\", \"lastName\": \"tester\", \"personalEmail\": \"info@a-webco.net\", \"phone\": \"999-999-9999\", \"state\": \"AZ\", \"office\": \"JARS Corporate\", \"department\": \"Delivery & Dispatch\", \"jobTitle\": \"Dispatcher\", \"roleId\": \"2\", \"startDate\": \"2026-06-30\", \"hasFaCard\": true}','2026-06-23 17:46:50'),(6,6,'Jerold Dodds','Jerold.Dodds@jarscannabis.com','onboard','{\"firstName\": \"onboard\", \"lastName\": \"tester2\", \"personalEmail\": \"info@a-webco.net\", \"phone\": \"999-999-9999\", \"state\": \"AZ\", \"office\": \"JARS Corporate\", \"department\": \"Delivery & Dispatch\", \"jobTitle\": \"Dispatcher\", \"roleId\": \"2\", \"startDate\": \"2026-06-30\", \"hasFaCard\": true}','2026-06-23 17:50:10'),(7,7,'Jerold Dodds','Jerold.Dodds@jarscannabis.com','onboard','{\"firstName\": \"onboard\", \"lastName\": \"tester3\", \"personalEmail\": \"info@a-webco2.net\", \"phone\": \"248-877-8775\", \"state\": \"AZ\", \"office\": \"JARS Corporate\", \"department\": \"Retail Operations\", \"jobTitle\": \"Sales Associate\", \"roleId\": \"4\", \"startDate\": \"2026-06-23\", \"hasFaCard\": true}','2026-06-23 17:54:25'),(8,7,'Jerold Dodds',NULL,'offboard','{\"employee_id\": \"7\"}','2026-06-23 18:08:08'),(9,5,'Jerold Dodds',NULL,'offboard','{\"employee_id\": \"5\"}','2026-06-23 18:13:03'),(10,1,'Jerold Dodds',NULL,'offboard','{\"employee_id\": \"1\"}','2026-06-23 18:16:18'),(11,2,'Jerold Dodds',NULL,'offboard','{\"employee_id\": \"2\"}','2026-06-23 18:16:23'),(12,3,'Jerold Dodds',NULL,'offboard','{\"employee_id\": \"3\"}','2026-06-23 18:16:33'),(13,4,'Jerold Dodds',NULL,'offboard','{\"employee_id\": \"4\"}','2026-06-23 18:16:36'),(14,2,'Jerold Dodds',NULL,'offboard','{\"employee_id\": \"2\"}','2026-06-23 18:17:19'),(15,4,'Jerold Dodds',NULL,'offboard','{\"employee_id\": \"4\"}','2026-06-23 18:17:35'),(16,2,'Jerold Dodds',NULL,'offboard','{\"employee_id\": \"2\"}','2026-06-23 18:17:39'),(17,2,'Jerold Dodds',NULL,'offboard','{\"employee_id\": \"2\"}','2026-06-23 18:17:56'),(18,2,'Jerold Dodds',NULL,'offboard','{\"employee_id\": \"2\"}','2026-06-23 18:18:36'),(19,3,'Jerold Dodds',NULL,'offboard','{\"employee_id\": \"3\"}','2026-06-23 18:18:41'),(20,1,'Jerold Dodds',NULL,'offboard','{\"employee_id\": \"1\"}','2026-06-23 18:18:46'),(21,4,'Jerold Dodds',NULL,'offboard','{\"employee_id\": \"4\"}','2026-06-23 18:18:49'),(22,8,'Jerold Dodds','Jerold.Dodds@jarscannabis.com','onboard','{\"firstName\": \"onboard\", \"lastName\": \"testing5\", \"personalEmail\": \"info@a-webco.net\", \"phone\": \"248-999-9999\", \"state\": \"AZ\", \"office\": \"JARS Corporate\", \"department\": \"Delivery & Dispatch\", \"jobTitle\": \"Accounting Associate\", \"roleId\": \"6\", \"startDate\": \"2026-06-24\", \"hasFaCard\": true}','2026-06-24 22:37:01'),(23,9,'Jerold Dodds','Jerold.Dodds@jarscannabis.com','onboard','{\"firstName\": \"Alexander\", \"lastName\": \"Test\", \"personalEmail\": \"atester@gmail.com\", \"phone\": \"555-555-5555\", \"state\": \"AZ\", \"office\": \"JARS Cave Creek\", \"department\": \"Marketing\", \"jobTitle\": \"District 1 Retail Manager\", \"roleId\": \"27\", \"startDate\": \"2026-06-24\", \"hasFaCard\": true, \"faCardDate\": \"\"}','2026-06-24 23:59:57'),(24,8,'Jerold Dodds',NULL,'offboard','{\"employee_id\": \"8\"}','2026-06-25 00:10:22'),(25,9,'Jerold Dodds',NULL,'offboard','{\"employee_id\": \"9\"}','2026-06-25 00:10:37'),(26,10,'Jerold Dodds','Jerold.Dodds@jarscannabis.com','onboard','{\"firstName\": \"Onboard\", \"lastName\": \"Newtest\", \"personalEmail\": \"info@awebllc.com\", \"phone\": \"222-222-2222\", \"state\": \"AZ\", \"office\": \"JARS Arcadia\", \"department\": \"Procurement\", \"jobTitle\": \"Dispatcher\", \"roleId\": \"2\", \"startDate\": \"2026-06-25\", \"hasFaCard\": true, \"faCardDate\": \"\"}','2026-06-25 22:52:08'),(27,11,'Jerold Dodds','Jerold.Dodds@jarscannabis.com','onboard','{\"firstName\": \"Jerold\", \"lastName\": \"Tester\", \"personalEmail\": \"jd@awebllc.com\", \"phone\": \"999-999-9999\", \"state\": \"AZ\", \"office\": \"JARS Corporate\", \"department\": \"Information Technology\", \"jobTitle\": \"Helpdesk Technician\", \"roleId\": \"36\", \"startDate\": \"2026-06-25\", \"hasFaCard\": false, \"faCardDate\": \"2026-06-26\"}','2026-06-25 22:57:46'),(28,12,'Jerold Dodds','Jerold.Dodds@jarscannabis.com','onboard','{\"firstName\": \"Jerold2\", \"lastName\": \"TESTING5\", \"personalEmail\": \"info@a-webco.net\", \"phone\": \"939-999-9999\", \"state\": \"AZ\", \"office\": \"JARS Corporate\", \"department\": \"Delivery & Dispatch\", \"jobTitle\": \"Dispatcher\", \"roleId\": \"2\", \"startDate\": \"2026-06-27\", \"hasFaCard\": true, \"faCardDate\": \"\"}','2026-06-25 23:11:29'),(29,13,'Jerold Dodds','Jerold.Dodds@jarscannabis.com','onboard','{\"firstName\": \"Jerold\", \"lastName\": \"TESTING 10\", \"personalEmail\": \"info@a-webco.net\", \"phone\": \"293-939-9393\", \"state\": \"AZ\", \"office\": \"JARS Corporate\", \"department\": \"Delivery & Dispatch\", \"jobTitle\": \"Dispatcher\", \"roleId\": \"2\", \"startDate\": \"2026-06-25\", \"hasFaCard\": true, \"faCardDate\": \"\"}','2026-06-25 23:15:30'),(30,15,'Jerold Dodds','Jerold.Dodds@jarscannabis.com','onboard','{\"firstName\": \"TRUE_TEST\", \"lastName\": \"TESTER10\", \"personalEmail\": \"info@vegasunlocked.com\", \"phone\": \"222-233-3329\", \"state\": \"AZ\", \"office\": \"JARS Arcadia\", \"department\": \"Delivery & Dispatch\", \"jobTitle\": \"Dispatcher\", \"roleId\": \"2\", \"startDate\": \"2026-07-01\", \"hasFaCard\": true, \"faCardDate\": \"\"}','2026-06-25 23:26:14'),(31,15,'Jerold Dodds',NULL,'offboard','{\"employee_id\": \"15\"}','2026-06-25 23:27:47'),(32,16,'Jerold Dodds','Jerold.Dodds@jarscannabis.com','onboard','{\"firstName\": \"TEST101\", \"lastName\": \"TEST1011\", \"personalEmail\": \"test@testerrrrr.com\", \"phone\": \"939-939-9393\", \"state\": \"AZ\", \"office\": \"JARS Corporate\", \"department\": \"Delivery & Dispatch\", \"jobTitle\": \"Dispatcher\", \"roleId\": \"2\", \"startDate\": \"2026-06-25\", \"hasFaCard\": false, \"faCardDate\": \"2026-06-27\"}','2026-06-25 23:47:30'),(33,16,'Jerold Dodds',NULL,'offboard','{\"employee_id\": \"16\"}','2026-06-26 00:05:37'),(34,13,'Jerold Dodds',NULL,'offboard','{\"employee_id\": \"13\"}','2026-06-26 00:17:51'),(35,12,'Jerold Dodds',NULL,'offboard','{\"employee_id\": \"12\"}','2026-06-26 00:18:26'),(36,11,'Jerold Dodds',NULL,'offboard','{\"employee_id\": \"11\"}','2026-06-26 00:18:47'),(37,10,'Jerold Dodds',NULL,'offboard','{\"employee_id\": \"10\"}','2026-06-26 00:19:17'),(38,6,'Jerold Dodds',NULL,'offboard','{\"employee_id\": \"6\"}','2026-06-26 00:19:50'),(39,17,'Jerold Dodds','Jerold.Dodds@jarscannabis.com','onboard','{\"firstName\": \"jerold\", \"lastName\": \"testing500\", \"personalEmail\": \"info@a-webco.net\", \"phone\": \"393-939-9393\", \"state\": \"AZ\", \"office\": \"JARS Corporate\", \"department\": \"Delivery & Dispatch\", \"jobTitle\": \"Dispatcher\", \"roleId\": \"2\", \"startDate\": \"2026-06-25\", \"hasFaCard\": false, \"faCardDate\": \"2026-06-30\"}','2026-06-26 00:27:52');
/*!40000 ALTER TABLE `form_submissions` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `locations`
--

DROP TABLE IF EXISTS `locations`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8mb4 */;
CREATE TABLE `locations` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `name` varchar(255) NOT NULL,
  `state` varchar(100) NOT NULL,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=20 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `locations`
--

LOCK TABLES `locations` WRITE;
/*!40000 ALTER TABLE `locations` DISABLE KEYS */;
INSERT INTO `locations` VALUES (1,'JARS Arcadia','AZ'),(2,'JARS Globe','AZ'),(3,'JARS Mesa','AZ'),(4,'JARS Payson','AZ'),(5,'JARS Safford','AZ'),(6,'JARS Tucson','AZ'),(7,'JARS Cave Creek','AZ'),(8,'JARS El Mirage','AZ'),(9,'JARS Metrocenter','AZ'),(10,'JARS Peoria','AZ'),(11,'JARS Somerton','AZ'),(12,'JARS Stash House','AZ'),(13,'JARS Tolleson','AZ'),(14,'JARS Kingman','AZ'),(15,'JARS New River','AZ'),(16,'JARS North Phoenix','AZ'),(17,'JARS Prescott Valley','AZ'),(18,'JARS Corporate','AZ'),(19,'JARS Distribution Center','AZ');
/*!40000 ALTER TABLE `locations` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `platforms`
--

DROP TABLE IF EXISTS `platforms`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8mb4 */;
CREATE TABLE `platforms` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `name` varchar(255) NOT NULL,
  `description` text DEFAULT NULL,
  `department_id` int(11) DEFAULT NULL,
  PRIMARY KEY (`id`),
  KEY `fk_platform_department` (`department_id`),
  CONSTRAINT `fk_platform_department` FOREIGN KEY (`department_id`) REFERENCES `departments` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=7 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `platforms`
--

LOCK TABLES `platforms` WRITE;
/*!40000 ALTER TABLE `platforms` DISABLE KEYS */;
INSERT INTO `platforms` VALUES (1,'clickup','task software',NULL),(2,'samsara','vehicle management software',6),(3,'Dutchie','',6),(4,'Microsoft 365','',6),(5,'Alpine IQ','',NULL),(6,'PowerAutomate',NULL,1);
/*!40000 ALTER TABLE `platforms` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `role_platform_mapping`
--

DROP TABLE IF EXISTS `role_platform_mapping`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8mb4 */;
CREATE TABLE `role_platform_mapping` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `role_id` int(11) DEFAULT NULL,
  `platform_id` int(11) DEFAULT NULL,
  `provisioning_action` enum('automatic','manual') DEFAULT 'automatic',
  PRIMARY KEY (`id`),
  KEY `role_id` (`role_id`),
  KEY `platform_id` (`platform_id`),
  CONSTRAINT `role_platform_mapping_ibfk_1` FOREIGN KEY (`role_id`) REFERENCES `roles` (`id`),
  CONSTRAINT `role_platform_mapping_ibfk_2` FOREIGN KEY (`platform_id`) REFERENCES `platforms` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=16 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `role_platform_mapping`
--

LOCK TABLES `role_platform_mapping` WRITE;
/*!40000 ALTER TABLE `role_platform_mapping` DISABLE KEYS */;
INSERT INTO `role_platform_mapping` VALUES (1,1,1,'automatic'),(2,3,2,'automatic'),(3,2,2,'automatic'),(4,5,1,'automatic'),(5,5,3,'automatic'),(6,5,4,'automatic'),(7,2,4,'automatic'),(8,2,3,'automatic'),(9,2,5,'automatic'),(10,2,1,'automatic'),(11,41,5,'automatic'),(12,41,3,'automatic'),(13,41,2,'automatic'),(14,41,4,'automatic'),(15,41,1,'automatic');
/*!40000 ALTER TABLE `role_platform_mapping` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `roles`
--

DROP TABLE IF EXISTS `roles`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8mb4 */;
CREATE TABLE `roles` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `role_name` varchar(255) NOT NULL,
  `department` varchar(255) DEFAULT NULL,
  `state` varchar(100) DEFAULT NULL,
  `department_id` int(11) DEFAULT NULL,
  PRIMARY KEY (`id`),
  KEY `fk_role_department` (`department_id`),
  CONSTRAINT `fk_role_department` FOREIGN KEY (`department_id`) REFERENCES `departments` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=63 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `roles`
--

LOCK TABLES `roles` WRITE;
/*!40000 ALTER TABLE `roles` DISABLE KEYS */;
INSERT INTO `roles` VALUES (1,'CTO','','',6),(2,'Dispatcher','','',4),(3,'Driver','','',4),(4,'Sales Associate',NULL,NULL,11),(5,'IT Help Desk','','',6),(6,'Accounting Associate',NULL,NULL,1),(7,'Accounts Payable Manager',NULL,NULL,1),(8,'Accounts Payable Specialist',NULL,NULL,1),(9,'Compliance Associate',NULL,NULL,2),(10,'Compliance Manager',NULL,NULL,2),(11,'Compliance Officer',NULL,NULL,2),(12,'Controller',NULL,NULL,1),(13,'Corporate Merchandiser',NULL,NULL,11),(14,'Corporate Trainer',NULL,NULL,5),(15,'Customer Success Associate',NULL,NULL,3),(16,'Customer Success Lead',NULL,NULL,3),(17,'Customer Success Manager / Delivery Dispatch Manager',NULL,NULL,3),(18,'Data Entry Clerk',NULL,NULL,11),(19,'Data Entry Supervisor',NULL,NULL,1),(20,'Digital Marketer',NULL,NULL,8),(21,'Director of Human Resource',NULL,NULL,5),(22,'Director of IT',NULL,NULL,6),(23,'Director of Marketing',NULL,NULL,8),(24,'Director of Operations',NULL,NULL,11),(25,'Dispatch Associate',NULL,NULL,4),(26,'Dispatch Team Lead',NULL,NULL,4),(27,'District 1 Retail Manager',NULL,NULL,11),(28,'District 2 Retail Manager',NULL,NULL,11),(29,'District 4 Retail Manager',NULL,NULL,11),(30,'Events Coordinator',NULL,NULL,8),(31,'Executive Administrator',NULL,NULL,9),(32,'Executive Assistant',NULL,NULL,9),(33,'Facilties & Office Procurement Specialist',NULL,NULL,10),(34,'Fleet Coordinator',NULL,NULL,4),(35,'Head of Maintenance',NULL,NULL,7),(36,'Helpdesk Technician',NULL,NULL,6),(37,'Human Resource Associate',NULL,NULL,5),(38,'Human Resource Recruiter',NULL,NULL,5),(39,'Information Technology Associate',NULL,NULL,6),(40,'Information Technology Manager',NULL,NULL,6),(41,'Inventory Compliance Specialist',NULL,NULL,2),(42,'Junior Graphic Designer',NULL,NULL,8),(43,'Managing Partner',NULL,NULL,9),(44,'Marketing Assistant',NULL,NULL,8),(45,'Online Integrations Associate',NULL,NULL,8),(46,'Procurement Manager',NULL,NULL,10),(47,'Project Manager',NULL,NULL,13),(48,'Robot',NULL,NULL,9),(49,'Sales Admin',NULL,NULL,12),(50,'Senior Accountant',NULL,NULL,1),(51,'Senior Graphic Designer',NULL,NULL,8),(52,'Senior Human Resource Manager',NULL,NULL,5),(53,'Senior Human Resource Recruiter',NULL,NULL,5),(54,'Senior Information Technology Associate',NULL,NULL,6),(55,'Social Media Specialist',NULL,NULL,8),(56,'SPEC',NULL,NULL,NULL),(57,'Vertical Recruiting Coordinator',NULL,NULL,13),(58,'Vice President of Compliance',NULL,NULL,2),(59,'Vice President of Sales',NULL,NULL,12),(60,'VP of Finance',NULL,NULL,1),(61,'VP of Operations',NULL,NULL,11),(62,'VP of Vertical Operations',NULL,NULL,13);
/*!40000 ALTER TABLE `roles` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `task_templates`
--

DROP TABLE IF EXISTS `task_templates`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8mb4 */;
CREATE TABLE `task_templates` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `action_type` varchar(50) NOT NULL,
  `task_name` varchar(255) NOT NULL,
  `task_description` text DEFAULT NULL,
  `condition_state` varchar(100) DEFAULT NULL,
  `condition_department_id` int(11) DEFAULT NULL,
  `condition_role_id` int(11) DEFAULT NULL,
  `condition_platform_id` int(11) DEFAULT NULL,
  `clickup_list_id` varchar(100) DEFAULT NULL,
  PRIMARY KEY (`id`),
  KEY `condition_department_id` (`condition_department_id`),
  KEY `condition_role_id` (`condition_role_id`),
  CONSTRAINT `task_templates_ibfk_1` FOREIGN KEY (`condition_department_id`) REFERENCES `departments` (`id`),
  CONSTRAINT `task_templates_ibfk_2` FOREIGN KEY (`condition_role_id`) REFERENCES `roles` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=21 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `task_templates`
--

LOCK TABLES `task_templates` WRITE;
/*!40000 ALTER TABLE `task_templates` DISABLE KEYS */;
INSERT INTO `task_templates` VALUES (1,'onboard','Obtain Finger Prints','Assigned: Compliance',NULL,NULL,NULL,NULL,NULL),(2,'onboard','Create Duchie Profile','Assigned: Compliance',NULL,NULL,NULL,NULL,NULL),(3,'onboard','Link Facility Agent (FA) Card','Assigned: Compliance',NULL,NULL,NULL,NULL,NULL),(4,'onboard','Grant Door Access','Assigned: Information Technology',NULL,NULL,NULL,NULL,NULL),(5,'onboard','Fire Ready to Start Email','Assigned: Human Resources',NULL,NULL,NULL,NULL,NULL),(6,'onboard','Provision Microsoft 365 Account','Ensure user has valid E3/E5 license and mailbox setup.',NULL,NULL,NULL,NULL,NULL),(7,'onboard','Create SharePoint Employee Folder','Verify folder structure exists in the Personnel site.',NULL,NULL,NULL,NULL,NULL),(8,'onboard','Assign Hardware & Workstation','Coordinate with procurement for laptop/peripherals.',NULL,NULL,NULL,NULL,NULL),(9,'onboard','Schedule IT Orientation','15-minute sync to review security policies and MFA setup.',NULL,NULL,NULL,NULL,NULL),(10,'onboard','Add to Departmental Teams Channels','Ensure user is added to relevant digital workspace.',NULL,NULL,NULL,NULL,NULL),(11,'offboard','Archive Fingerprint Records','Confirm compliance has archived digital/physical fingerprint records.',NULL,NULL,NULL,NULL,NULL),(12,'offboard','Revoke Duchie Profile','Disable user access in Duchie POS.',NULL,NULL,NULL,NULL,NULL),(13,'offboard','Deactivate FA Card','Unlink and deactivate Facility Agent card in state registry.',NULL,NULL,NULL,NULL,NULL),(14,'offboard','Revoke Door Access','Disable badge/mobile access in Alarm.com/Brivo.',NULL,NULL,NULL,NULL,NULL),(15,'offboard','Send Termination Email','Send final payroll and exit documentation email.',NULL,NULL,NULL,NULL,NULL),(16,'offboard','Deactivate Microsoft 365','Convert to shared mailbox and remove E3/E5 license.',NULL,NULL,NULL,NULL,NULL),(17,'offboard','Archive SharePoint Folder','Move employee folder to the \"Inactive\" SharePoint directory.',NULL,NULL,NULL,NULL,NULL),(18,'offboard','Recover Hardware','Collect laptop, peripherals, and office keys.',NULL,NULL,NULL,NULL,NULL),(19,'offboard','Conduct IT Exit Interview','Verify all company data is removed from personal devices.',NULL,NULL,NULL,NULL,NULL),(20,'offboard','Remove from Teams/Groups','Remove user from all departmental channels and distribution lists.',NULL,NULL,NULL,NULL,NULL);
/*!40000 ALTER TABLE `task_templates` ENABLE KEYS */;
UNLOCK TABLES;
/*!40103 SET TIME_ZONE=@OLD_TIME_ZONE */;

/*!40101 SET SQL_MODE=@OLD_SQL_MODE */;
/*!40014 SET FOREIGN_KEY_CHECKS=@OLD_FOREIGN_KEY_CHECKS */;
/*!40014 SET UNIQUE_CHECKS=@OLD_UNIQUE_CHECKS */;
/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
/*!40111 SET SQL_NOTES=@OLD_SQL_NOTES */;

-- Dump completed on 2026-07-13 12:06:09
