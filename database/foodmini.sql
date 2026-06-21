-- phpMyAdmin SQL Dump
-- version 5.2.1
-- https://www.phpmyadmin.net/
--
-- Host: 127.0.0.1
-- Generation Time: Jun 21, 2026 at 04:58 PM
-- Server version: 10.4.32-MariaDB
-- PHP Version: 8.0.30

SET SQL_MODE = "NO_AUTO_VALUE_ON_ZERO";
START TRANSACTION;
SET time_zone = "+00:00";


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;

--
-- Database: `foodmini`
--

-- --------------------------------------------------------

--
-- Table structure for table `alembic_version`
--

CREATE TABLE `alembic_version` (
  `version_num` varchar(32) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `alembic_version`
--

INSERT INTO `alembic_version` (`version_num`) VALUES
('69996121277c');

-- --------------------------------------------------------

--
-- Table structure for table `carts`
--

CREATE TABLE `carts` (
  `id` int(11) NOT NULL,
  `user_id` int(11) NOT NULL,
  `food_id` int(11) NOT NULL,
  `quantity` int(11) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- --------------------------------------------------------

--
-- Table structure for table `categories`
--

CREATE TABLE `categories` (
  `id` int(11) NOT NULL,
  `name` varchar(100) NOT NULL,
  `icon` varchar(255) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `categories`
--

INSERT INTO `categories` (`id`, `name`, `icon`) VALUES
(1, 'Cơm', 'rice.png'),
(2, 'Bún/Phở', 'pho.png'),
(3, 'Trà sữa', 'milk-tea.png'),
(4, 'Đồ uống', 'drink.png'),
(5, 'Ăn vặt', 'snack.png');

-- --------------------------------------------------------

--
-- Table structure for table `deliveries`
--

CREATE TABLE `deliveries` (
  `id` int(11) NOT NULL,
  `order_id` int(11) DEFAULT NULL,
  `shipper_id` int(11) DEFAULT NULL,
  `status` varchar(50) DEFAULT NULL,
  `created_at` datetime DEFAULT NULL,
  `location` varchar(255) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- --------------------------------------------------------

--
-- Table structure for table `fooddaily`
--

CREATE TABLE `fooddaily` (
  `id` int(11) NOT NULL,
  `food_id` int(11) NOT NULL,
  `inventory_date` date NOT NULL,
  `quantity` int(11) DEFAULT NULL,
  `remaining` int(11) DEFAULT NULL,
  `is_available` tinyint(1) DEFAULT 1
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `fooddaily`
--

INSERT INTO `fooddaily` (`id`, `food_id`, `inventory_date`, `quantity`, `remaining`, `is_available`) VALUES
(1, 59, '2026-06-18', 5, 5, 1),
(2, 60, '2026-06-18', 5, 5, 0),
(3, 61, '2026-06-18', 10, 10, 1),
(4, 59, '2026-06-19', 5, 5, 1),
(5, 60, '2026-06-19', 5, 5, 1),
(6, 61, '2026-06-19', 10, 10, 0),
(7, 62, '2026-06-19', 5, 5, 1);

-- --------------------------------------------------------

--
-- Table structure for table `foods`
--

CREATE TABLE `foods` (
  `id` int(11) NOT NULL,
  `restaurant_id` int(11) DEFAULT NULL,
  `name` varchar(100) NOT NULL,
  `price` float NOT NULL,
  `stock` int(11) DEFAULT NULL,
  `image` varchar(255) DEFAULT NULL,
  `description` text DEFAULT NULL,
  `status` varchar(50) DEFAULT 'active',
  `category_id` int(11) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `foods`
--

INSERT INTO `foods` (`id`, `restaurant_id`, `name`, `price`, `stock`, `image`, `description`, `status`, `category_id`) VALUES
(25, 5, 'Cơm rang dưa bò', 30000, 100, 'images/comrangduabo.jpg', NULL, 'active', NULL),
(26, 5, 'Cơm heo xào sả ớt', 30000, 100, 'images/comheoxaosaot.jpg', NULL, 'active', NULL),
(27, 5, 'Cơm thịt heo kho đậu hũ', 30000, 100, 'images/comthitheokhodauhu.jpg', NULL, 'active', NULL),
(28, 5, 'Cơm chả cá Nha Trang rim', 30000, 100, 'images/comchacanhatrangrim.jpg', NULL, 'active', NULL),
(29, 5, 'Cơm thịt kho hột vịt', 30000, 100, 'images/comthitkhohotvit.jpg', NULL, 'active', NULL),
(30, 5, 'Cơm cá ngừ kho dưa', 30000, 100, 'images/comcangukhodua.jpg', NULL, 'active', NULL),
(31, 5, 'Bò húc Thái kèm tẩy đá', 20000, 100, 'images/bohucthaikemtayda.jpg', NULL, 'active', NULL),
(32, 5, 'Bò húc Việt kèm tẩy đá', 17000, 100, 'images/bohucvietkemtayda.jpg', NULL, 'active', NULL),
(33, 3, 'Cold Whisk', 40000, 100, 'images/coldwhisk.jpg', NULL, 'active', NULL),
(34, 3, 'Cold Oat', 50000, 100, 'images/coldoat.jpg', NULL, 'active', NULL),
(35, 3, 'Cold Fresh', 35000, 100, 'images/coldfresh.jpg', NULL, 'active', NULL),
(36, 3, 'Latte Houjicha', 35000, 100, 'images/lattehoujicha.jpg', NULL, 'active', NULL),
(37, 3, 'Latte Oat', 45000, 100, 'images/latteoat.jpg', NULL, 'active', NULL),
(38, 3, 'Cà phê đen', 13000, 100, 'images/capheden.jpg', NULL, 'active', NULL),
(39, 3, 'Cà phê sữa', 15000, 100, 'images/caphesua.jpg', NULL, 'active', NULL),
(40, 3, 'Bạc sỉu', 18000, 100, 'images/bacsieu.jpg', NULL, 'active', NULL),
(41, 3, 'Phê muối', 20000, 100, 'images/phemuoi.jpg', NULL, 'active', NULL),
(42, 3, 'Cacao Latte', 25000, 100, 'images/cacaolatte.jpg', NULL, 'active', NULL),
(43, 3, 'Cacao Muối', 27000, 100, 'images/cacaomuoi.jpg', NULL, 'active', NULL),
(44, 3, 'Matcha Latte', 30000, 100, 'images/matchalatte.jpg', NULL, 'active', NULL),
(45, 3, 'Matcha kem muối', 30000, 100, 'images/matchakemuoi.jpg', NULL, 'active', NULL),
(46, 3, 'Matcha tàu hũ', 30000, 100, 'images/matchatauhu.jpg', NULL, 'active', NULL),
(47, 4, 'Bún riêu cua', 25000, 100, 'images/bunrieucua.jpg', NULL, 'active', NULL),
(48, 4, 'Bún riêu xương', 30000, 100, 'images/bunrieuxuong.jpg', NULL, 'active', NULL),
(49, 4, 'Bún riêu thịt lát', 30000, 100, 'images/bunrieuthitlat.jpg', NULL, 'active', NULL),
(50, 4, 'Bún riêu giò', 35000, 100, 'images/bunrieugio.jpg', NULL, 'active', NULL),
(51, 1, 'Cơm tấm sườn nướng', 35000, 100, 'images/comtamsuonnuong.jpg', NULL, 'active', NULL),
(52, 1, 'Cơm tấm bì chả', 30000, 100, 'images/comtambicha.jpg', NULL, 'active', NULL),
(53, 1, 'Cơm tấm sườn trứng ốp la', 40000, 100, 'images/comtamsuontrungopla.jpg', NULL, 'active', NULL),
(54, 2, 'Bún bò Huế đặc biệt', 45000, 100, 'images/bunbohuedacbiet.jpg', NULL, 'active', NULL),
(55, 2, 'Bún bò tái nạm', 40000, 100, 'images/bunbotainam.jpg', NULL, 'active', NULL),
(56, 2, 'Bún bò giò heo', 42000, 100, 'images/bunbogioheo.jpg', NULL, 'active', NULL),
(59, 6, 'Cơm sườn', 30000, 5, 'images/Cơm tấm Tâm/comsuon.png', '', 'active', 1),
(60, 6, 'Cơm sườn', 30000, 5, 'images/Cơm tấm Tâm/comsuon.png', '', 'active', 1),
(61, 6, 'Cơm gà xối mỡ', 35000, 10, 'images/Cơm tấm Tâm/comgaxoimo.png', '', 'active', 1),
(62, 8, 'pho bo', 35000, 5, 'images/ThiF/phobo.png', '', 'active', 1);

-- --------------------------------------------------------

--
-- Table structure for table `orders`
--

CREATE TABLE `orders` (
  `id` int(11) NOT NULL,
  `user_id` int(11) DEFAULT NULL,
  `total_price` float DEFAULT NULL,
  `status` varchar(50) DEFAULT NULL,
  `shipper_id` int(11) DEFAULT NULL,
  `delivery_address` varchar(255) DEFAULT NULL,
  `payment_method` varchar(50) DEFAULT NULL,
  `restaurant_id` int(11) DEFAULT NULL,
  `created_at` datetime DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `orders`
--

INSERT INTO `orders` (`id`, `user_id`, `total_price`, `status`, `shipper_id`, `delivery_address`, `payment_method`, `restaurant_id`, `created_at`) VALUES
(1, 31, 75000, 'Pending', NULL, 'KTX OU', 'COD', 1, '2026-06-18 20:48:10'),
(2, 31, 40000, 'Pending', NULL, 'KTX OU', 'COD', 3, '2026-06-18 20:55:40'),
(3, 31, 35000, 'Pending', NULL, 'KTX OU', 'COD', 1, '2026-06-18 21:02:52'),
(4, 31, 30000, 'Shipping', 34, 'KTX OU', 'COD', 6, '2026-06-18 21:13:01'),
(5, 31, 30000, 'Shipping', 34, 'KTX OU', 'COD', 6, '2026-06-18 21:24:13'),
(6, 17, 35000, 'Pending', NULL, 'KTX OU', 'COD', 1, '2026-06-18 23:22:53'),
(7, 17, 30000, 'Shipping', 34, 'KTX OU', 'COD', 6, '2026-06-19 02:06:28'),
(8, 17, 60000, 'Shipping', 34, 'KTX OU', 'COD', 6, '2026-06-19 02:30:55'),
(9, 17, 70000, 'Shipping', 34, 'KTX OU', 'COD', 6, '2026-06-19 02:33:21'),
(10, 17, 35000, 'Completed', 34, 'KTX OU', 'COD', 6, '2026-06-19 02:34:00'),
(11, 17, 35000, 'Completed', 34, 'KTX OU', 'COD', 6, '2026-06-19 02:40:48'),
(12, 17, 35000, 'Confirmed', NULL, 'KTX OU', 'COD', 6, '2026-06-19 02:50:37'),
(13, 17, 105000, 'Completed', 34, 'KTX OU', 'COD', 6, '2026-06-19 02:57:59'),
(14, 17, 35000, 'Completed', 34, 'KTX OU', 'COD', 6, '2026-06-19 03:04:31'),
(15, 17, 105000, 'Completed', 34, 'KTX OU', 'COD', 6, '2026-06-19 03:05:22'),
(16, 17, 35000, 'Pending', NULL, 'KTX OU', 'COD', 6, '2026-06-19 03:09:46'),
(17, 17, 35000, 'Completed', 34, 'KTX OU', 'COD', 6, '2026-06-19 03:15:01'),
(18, 17, 35000, 'Delivered', 34, 'KTX OU', 'COD', 6, '2026-06-19 03:19:36'),
(19, 17, 90000, 'Delivered', 34, 'KTX OU', 'COD', 6, '2026-06-19 03:21:43'),
(20, 17, 60000, 'Delivered', 34, 'KTX OU', 'COD', 6, '2026-06-19 03:25:12'),
(21, 17, 35000, 'Delivered', 34, 'KTX OU', 'COD', 6, '2026-06-19 03:27:44'),
(22, 17, 35000, 'Delivered', 34, 'KTX OU', 'COD', 6, '2026-06-19 03:32:00'),
(23, 17, 35000, 'Delivered', 34, 'KTX OU', 'COD', 6, '2026-06-19 03:38:55'),
(24, 17, 210000, 'Delivered', 34, 'KTX OU', 'COD', 6, '2026-06-19 03:41:11'),
(25, 17, 35000, 'Pending', NULL, 'KTX OU', 'COD', 1, '2026-06-19 03:47:24'),
(26, 17, 35000, 'Delivered', 34, 'KTX OU', 'COD', 6, '2026-06-19 03:48:50'),
(27, 17, 35000, 'Delivered', 34, 'KTX OU', 'COD', 6, '2026-06-19 04:08:08'),
(28, 17, 105000, 'Delivered', 34, 'KTX OU', 'COD', 6, '2026-06-19 04:10:33'),
(29, 17, 35000, 'Delivered', 34, 'KTX OU', 'COD', 8, '2026-06-19 04:15:36'),
(30, 17, 30000, 'Pending', NULL, 'KTX OU', 'COD', 6, '2026-06-20 15:22:44');

-- --------------------------------------------------------

--
-- Table structure for table `order_items`
--

CREATE TABLE `order_items` (
  `id` int(11) NOT NULL,
  `order_id` int(11) DEFAULT NULL,
  `food_id` int(11) DEFAULT NULL,
  `quantity` int(11) DEFAULT NULL,
  `price` float DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `order_items`
--

INSERT INTO `order_items` (`id`, `order_id`, `food_id`, `quantity`, `price`) VALUES
(1, 1, 51, 1, 35000),
(2, 1, 53, 1, 40000),
(3, 2, 33, 1, 40000),
(4, 3, 51, 1, 35000),
(5, 4, 60, 1, 30000),
(6, 5, 60, 1, 30000),
(7, 6, 51, 1, 35000),
(8, 7, 60, 1, 30000),
(9, 8, 60, 2, 30000),
(10, 9, 61, 2, 35000),
(11, 10, 61, 1, 35000),
(12, 11, 61, 1, 35000),
(13, 12, 61, 1, 35000),
(14, 13, 61, 3, 35000),
(15, 14, 61, 1, 35000),
(16, 15, 61, 3, 35000),
(17, 16, 61, 1, 35000),
(18, 17, 61, 1, 35000),
(19, 18, 61, 1, 35000),
(20, 19, 60, 3, 30000),
(21, 20, 60, 2, 30000),
(22, 21, 61, 1, 35000),
(23, 22, 61, 1, 35000),
(24, 23, 61, 1, 35000),
(25, 24, 61, 6, 35000),
(26, 25, 51, 1, 35000),
(27, 26, 61, 1, 35000),
(28, 27, 61, 1, 35000),
(29, 28, 61, 3, 35000),
(30, 29, 62, 1, 35000),
(31, 30, 60, 1, 30000);

-- --------------------------------------------------------

--
-- Table structure for table `payments`
--

CREATE TABLE `payments` (
  `id` int(11) NOT NULL,
  `order_id` int(11) NOT NULL,
  `method` varchar(50) DEFAULT NULL,
  `status` varchar(50) DEFAULT NULL,
  `created_at` datetime DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- --------------------------------------------------------

--
-- Table structure for table `restaurants`
--

CREATE TABLE `restaurants` (
  `id` int(11) NOT NULL,
  `owner_id` int(11) DEFAULT NULL,
  `name` varchar(100) NOT NULL,
  `created_at` datetime DEFAULT NULL,
  `image` varchar(255) DEFAULT NULL,
  `address` varchar(255) DEFAULT NULL,
  `phone` varchar(20) DEFAULT NULL,
  `open_time` time DEFAULT NULL,
  `close_time` time DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `restaurants`
--

INSERT INTO `restaurants` (`id`, `owner_id`, `name`, `created_at`, `image`, `address`, `phone`, `open_time`, `close_time`) VALUES
(1, 3, 'Com Tam Thuy Tien', '2026-05-15 16:02:21', 'comtam.jpg', 'A1', '0902222222', NULL, NULL),
(2, 6, 'Bun Bo Cam Tu', '2026-05-15 16:02:21', 'bunbo.jpg', 'E1', '0904444444', NULL, NULL),
(3, 9, 'Matcha House NgoaMatcha', '2026-05-15 16:02:21', 'ngoamatcha.jpg', 'A2', '0905555555', NULL, NULL),
(4, 10, 'Hanh Lan Kitchen', '2026-05-15 16:02:21', 'HanhLan.jpg', 'E2', '0906666666', NULL, NULL),
(5, 11, 'Nguyen Chien Food', '2026-05-15 16:02:21', 'nguyenchien.jpg', 'B3', '0907777777', NULL, NULL),
(6, 29, 'Cơm tấm Tâm', '2026-06-18 04:46:40', NULL, 'ktx khu B ', '0235679755', NULL, NULL),
(7, 36, 'Bà E', '2026-06-18 23:24:38', NULL, 'f4', '0654357432', NULL, NULL),
(8, 38, 'ThiF', '2026-06-19 04:13:52', NULL, 'd3', '0356854789', NULL, NULL);

-- --------------------------------------------------------

--
-- Table structure for table `reviews`
--

CREATE TABLE `reviews` (
  `id` int(11) NOT NULL,
  `user_id` int(11) NOT NULL,
  `food_id` int(11) NOT NULL,
  `rating` int(11) NOT NULL,
  `comment` text DEFAULT NULL,
  `created_at` datetime DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- --------------------------------------------------------

--
-- Table structure for table `tracking`
--

CREATE TABLE `tracking` (
  `id` int(11) NOT NULL,
  `order_id` int(11) DEFAULT NULL,
  `status` varchar(50) DEFAULT NULL,
  `note` varchar(255) DEFAULT NULL,
  `created_at` datetime DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- --------------------------------------------------------

--
-- Table structure for table `users`
--

CREATE TABLE `users` (
  `id` int(11) NOT NULL,
  `email` varchar(100) NOT NULL,
  `password` varchar(255) NOT NULL,
  `role` varchar(20) DEFAULT NULL,
  `created_at` datetime DEFAULT NULL,
  `phone` varchar(20) DEFAULT NULL,
  `address` varchar(255) DEFAULT NULL,
  `fullname` varchar(100) NOT NULL,
  `status` varchar(20) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `users`
--

INSERT INTO `users` (`id`, `email`, `password`, `role`, `created_at`, `phone`, `address`, `fullname`, `status`) VALUES
(1, 'admin123@gmail.com', 'Abc123@', 'admin', '2026-05-15 15:37:52', '0123456789', 'A1', '', NULL),
(2, 'thuyduong1@gmail.com', 'Abc123@', 'user', '2026-05-15 15:37:52', '0123456790', 'B3', '', NULL),
(3, 'thuytien1@gmail.com', 'Abc123@', 'vendor', '2026-05-15 15:37:52', '0123456791', 'C6', '', NULL),
(4, 'huyhoang1@gmail.com', 'Abc123@', 'user', '2026-05-15 15:37:52', '0123456792', 'D2', '', NULL),
(5, 'tuananh1@gmail.com', 'Abc123@', 'shipper', '2026-05-15 15:37:52', '0123456793', 'F2', '', NULL),
(6, 'camtu1@gmail.com', 'Abc123@', 'vendor', '2026-05-15 15:37:52', '0123456794', 'E1', '', NULL),
(7, 'tiendat1@gmail.com', 'Abc123@', 'user', '2026-05-15 15:37:52', '0123456795', 'B4', '', NULL),
(8, 'diepchi1@gmail.com', 'Abc123@', 'user', '2026-05-15 15:37:52', '0123456796', 'A3', '', NULL),
(9, 'ngoamatcha1@gmail.com', 'Abc123@', 'vendor', '2026-05-15 15:53:49', '0123456797', 'A2', '', NULL),
(10, 'hanhlan1@gmail.com', 'Abc123@', 'vendor', '2026-05-15 15:53:49', '0123456798', 'E2', '', NULL),
(11, 'nguyenchien1@gmail.com', 'Abc123@', 'vendor', '2026-05-15 15:53:49', '0123456799', 'B3', '', NULL),
(12, 'nguyenvana1@gmail.com', 'scrypt:32768:8:1$RUMuu2Flx70CkDxd$82d1ee7fc35b77422affff309cbc598a8210229aad658e7bce610d6707e32d2dba5f67ce42ca392f59c3436d662ba0fd09acb823235a90968558fe8bf9c5b13e', 'user', '2026-05-17 07:21:20', '0654357432', 'A2', 'Nguyễn Văn A', NULL),
(13, 'nguyenvanb1@gmail.com', 'scrypt:32768:8:1$fyf3tboKYR5W3rbC$9428b22648e940a925417e4e4a8a50cf6f93d7029a632667390c99341f2d02612c8fbf158edeebecf519643ce290eba38bf8dd77665275fd72b47ad36c9fb572', 'user', '2026-05-17 07:26:58', '01235665432', 'B1', 'nguyễn văn b', NULL),
(14, 'nguyenvanc1@gmail.com', 'scrypt:32768:8:1$uO28aesOWEEb75uy$d5feb5e8786a0e4d1ffa7572a2498b3bdaaf87f80164cbed56cad89b099965f54c18f721171a57ae954f4995bd7a47127f30b4727350bde77b8df36b71158605', 'user', '2026-05-17 07:49:04', '0456789998', 'B1', 'nguyễn văn c', NULL),
(15, 'nguyenvanduong@gmail.com', 'scrypt:32768:8:1$kBeiHKc3beoLAXqz$7ffa00f5ed6b4a19e50a692e08f6a16e7b56b992dbb31bb8dca0749b4182264cc8e2c2fdf486c645398a7748f77f5fc87df152fbd70a344f74f1743f2352b170', 'user', '2026-05-17 07:51:57', '0123566478', 'A2', 'Nguyễn Văn Dương', NULL),
(16, 'nguyenvana3@gmail.com', 'scrypt:32768:8:1$uTov7mmXnxEam1ap$a1f0bfbf2998fe8167074d181ffe05afa4ff1a9c58e659d35f378110105519d6ff01a18c11d3976765e759edaeb760f40bf947249d2bbc6ef94c406a6e9b3b1b', 'user', '2026-05-17 07:57:55', '0456789099', 'D1', 'nguyễn văn aa', NULL),
(17, '99duongmy180621@gmail.com', 'scrypt:32768:8:1$hQpammuUeGjIFSpO$605e7126cfb3492b7fcb59405290aed6246c74de30e35157a8697324836cf846a45ec4589b6121eec97b3522be3589441da49f7b0a669ae45bdb56bcda3d466d', 'admin', '2026-05-17 15:13:45', '0387499939', 'E1', 'Nguyễn Thị Thùy Dương', NULL),
(18, 'danthuy1@gmail.com', 'scrypt:32768:8:1$PTCZVLE8zDUY1DOA$2d91eb1f6a4ad0922a7a067b4acb66fd7dcdf3ba6372db7a51e04570e2534551b0b1c9e69661c50292432d8a1ee645c668af0e0f25d9bfd9b8d9cae06ad6af98', 'user', '2026-05-18 06:59:30', '012345678954', 'D1', 'Nguyễn Thị Đan Thùy', 'active'),
(19, 'nguyentiendat@gmail.com', 'scrypt:32768:8:1$pPRP5KGlU0vcAGXu$29068d104fc65dc0481b0b89f8471cfd0e3491b1f62638792d56b8b8321381b006f1edeb57ed879a46a92ce5a3e2f23c41157d556a3c1451ccbc27311b005744', 'user', '2026-06-12 18:53:17', '04678998680', 'D2', 'Nguyễn Tiến Đạt', 'active'),
(25, 'nguyenvana111@gmail.com', 'Abc123@', 'vendor', '2026-06-15 16:58:03', '04678998659', 'tòa B3', 'Quán ăn B3', 'active'),
(27, 'nguyenvana121@gmail.com', 'Abc123@', 'vendor', '2026-06-15 17:05:40', '0467899809', 'tòa B4', 'Quán ăn B4', 'active'),
(28, 'quanmixiu@gmail.com', 'scrypt:32768:8:1$JxW6FqtAJWwOyAuX$c0ef4cc04958808d56a58dc9b14ff6e9067c4436aae6e7406309471a848dc1d67d20e597ba8482e946f7d7845bfdd606c939da8d6db9ad27cd9bc160203f4edf', 'vendor', '2026-06-15 17:19:42', '0123678934', 'tòa nhà E2', 'Quán mì xíu', 'active'),
(29, 'comtamtam@gmail.com', 'scrypt:32768:8:1$Gr9dbgBG6rEsvbDl$7f21ec5eb585962d4d35ce0df6f4420db4eb109bb410c8c62a7881fd7e96e7c3a4629606082ddfb6c80521f766b8a4a079c8e011ce38591611e5f34dd5ebf5cb', 'vendor', '2026-06-16 18:38:36', '0235679755', 'Ktx khu B đại học Quốc Gia - Thủ Đức', 'Nguyễn Tâm', 'active'),
(30, 'nguyenquangvinh@gmail.com', 'scrypt:32768:8:1$clyKkRH0WszJkMgh$45fe60265808ccd151c1b41a4a56c86a5ee0425f408b57da738462828a9098bff6ee628f8acc1f5181f067402e1fa58a3bd703c4cd95f84ca24ebf7982d07241', 'user', '2026-06-17 04:56:29', '0123456789', 'D1', 'Nguyễn Quang Vinh', 'active'),
(31, 'nguyenthidiepchi@gmail.com', 'scrypt:32768:8:1$hiwAmX3STdn7GoZH$93607e3142152f75944ba6ae57c4e1feeb4c6ec9c392eeeda8691057a146d5aa7caa3ecc2120ae40614a0d11208f1997d4e59530f43dade594630d4401c15759', 'user', '2026-06-17 04:58:29', '01656307772', 'B2', 'Nguyễn Thị Diệp Chi', 'active'),
(32, 'nguyenthaophuong@gmail.com', 'scrypt:32768:8:1$JIpWzc1WZ6Cy5RDf$848720037fc14681ef23b9267c76cc177f99d07a98cc17a35694a12262408d759b73bdda1f438341f2a57608bd743fabb504269645848f7451ed083dd79e5711', 'vendor', '2026-06-18 15:29:39', '0898463832', 'Ktx khu B đại học Quốc Gia - Thủ Đức - Bcons', 'Nguyễn Thảo Phương', 'rejected'),
(33, 'nguyenxuanphuc@gmail.com', 'scrypt:32768:8:1$oonn3BBgr4gfsNFH$8934d114f199bcbf3cbbec0dc3e64e370a2699bc18c09c21929b038955722447675a1ea751730b9549934c0a4b55b9b079e0ab61a97f6b675b59b9f7b7b024a5', 'shipper', '2026-06-18 22:24:33', '0654357432', 'D5', 'nguyễn xuân phúc', 'pending'),
(34, 'tranvanc@gmail.com', 'scrypt:32768:8:1$vBhAVucwCoTQ9abU$c6a96154f7bf435a19b312003e1d90e66e7f330d70f6897d273e56b07d779cc21310e242260553ef3250cbe3a2fd58c6f6d214c05a602477cb66c2c7f5e2f9e8', 'shipper', '2026-06-18 22:26:23', '09467089434', 'f4', 'tran van c', 'active'),
(35, 'nguyenvand@gmail.com', 'scrypt:32768:8:1$scXCyulBKTLsSTSS$4a647f0bc85c7ac37e391a83c7ca058c9b3cbb1f4b3421e760b6f876dc5917ebff37d8640fa4a955ede1d8b5f993fa916ea979bbe9a46ddeee3e72810305b700', 'shipper', '2026-06-18 23:21:03', '', '', 'nguyễn văn d', 'active'),
(36, 'nguyenthie@gmail.com', 'scrypt:32768:8:1$MEmS4HGzglQ4UHRj$49d8cbd7f1c2484c5f0f2394edfc51e3949455fe726b3225d3880a69a62e3baed2e79e88971deebc1e9690f73cf6f261179b02e4369444bec3b3fc80a32ff4c4', 'vendor', '2026-06-18 23:22:13', '03456789921', 'D6', 'nguyễn thi e', 'active'),
(37, 'nguyenthih@gmail.com', 'scrypt:32768:8:1$xZA3hEoGX2AOa5ip$1e69306cb6b6a46677bb438393b41d2a510e6e183b2738bfb7569967eb6ca7429b3ecab86ce2a9244071ee730ed62ce3c2138c6d60d3e69a2ccf57de957d0642', 'shipper', '2026-06-19 03:55:10', '0234567899', 'h4', 'nguyen thi h', 'pending'),
(38, 'nguyenthif@gmail.com', 'scrypt:32768:8:1$KzYyobg8BJXkM4xp$c91dbbea4dbad4980d17729a6d5120b9c8944e87a1fabef90f882cba7aa899efcb0c0ac1facd265217791841bf02bce2d6501d9739a0dc71d927f5ba785832f3', 'vendor', '2026-06-19 04:12:38', '0356854789', 'd3', 'Nguyễn Thị F', 'active');

-- --------------------------------------------------------

--
-- Table structure for table `vendors`
--

CREATE TABLE `vendors` (
  `id` int(11) NOT NULL,
  `user_id` int(11) DEFAULT NULL,
  `status` varchar(20) DEFAULT NULL,
  `created_at` datetime DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Indexes for dumped tables
--

--
-- Indexes for table `alembic_version`
--
ALTER TABLE `alembic_version`
  ADD PRIMARY KEY (`version_num`);

--
-- Indexes for table `carts`
--
ALTER TABLE `carts`
  ADD PRIMARY KEY (`id`),
  ADD KEY `user_id` (`user_id`),
  ADD KEY `food_id` (`food_id`);

--
-- Indexes for table `categories`
--
ALTER TABLE `categories`
  ADD PRIMARY KEY (`id`);

--
-- Indexes for table `deliveries`
--
ALTER TABLE `deliveries`
  ADD PRIMARY KEY (`id`),
  ADD KEY `order_id` (`order_id`),
  ADD KEY `shipper_id` (`shipper_id`);

--
-- Indexes for table `fooddaily`
--
ALTER TABLE `fooddaily`
  ADD PRIMARY KEY (`id`),
  ADD KEY `food_id` (`food_id`);

--
-- Indexes for table `foods`
--
ALTER TABLE `foods`
  ADD PRIMARY KEY (`id`),
  ADD KEY `restaurant_id` (`restaurant_id`),
  ADD KEY `category_id` (`category_id`);

--
-- Indexes for table `orders`
--
ALTER TABLE `orders`
  ADD PRIMARY KEY (`id`),
  ADD KEY `user_id` (`user_id`),
  ADD KEY `shipper_id` (`shipper_id`),
  ADD KEY `restaurant_id` (`restaurant_id`);

--
-- Indexes for table `order_items`
--
ALTER TABLE `order_items`
  ADD PRIMARY KEY (`id`),
  ADD KEY `order_id` (`order_id`),
  ADD KEY `food_id` (`food_id`);

--
-- Indexes for table `payments`
--
ALTER TABLE `payments`
  ADD PRIMARY KEY (`id`),
  ADD KEY `order_id` (`order_id`);

--
-- Indexes for table `restaurants`
--
ALTER TABLE `restaurants`
  ADD PRIMARY KEY (`id`),
  ADD KEY `owner_id` (`owner_id`);

--
-- Indexes for table `reviews`
--
ALTER TABLE `reviews`
  ADD PRIMARY KEY (`id`),
  ADD KEY `user_id` (`user_id`),
  ADD KEY `food_id` (`food_id`);

--
-- Indexes for table `tracking`
--
ALTER TABLE `tracking`
  ADD PRIMARY KEY (`id`),
  ADD KEY `order_id` (`order_id`);

--
-- Indexes for table `users`
--
ALTER TABLE `users`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `email` (`email`);

--
-- Indexes for table `vendors`
--
ALTER TABLE `vendors`
  ADD PRIMARY KEY (`id`),
  ADD KEY `user_id` (`user_id`);

--
-- AUTO_INCREMENT for dumped tables
--

--
-- AUTO_INCREMENT for table `carts`
--
ALTER TABLE `carts`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT;

--
-- AUTO_INCREMENT for table `categories`
--
ALTER TABLE `categories`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=6;

--
-- AUTO_INCREMENT for table `deliveries`
--
ALTER TABLE `deliveries`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT;

--
-- AUTO_INCREMENT for table `fooddaily`
--
ALTER TABLE `fooddaily`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=8;

--
-- AUTO_INCREMENT for table `foods`
--
ALTER TABLE `foods`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=63;

--
-- AUTO_INCREMENT for table `orders`
--
ALTER TABLE `orders`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=31;

--
-- AUTO_INCREMENT for table `order_items`
--
ALTER TABLE `order_items`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=32;

--
-- AUTO_INCREMENT for table `payments`
--
ALTER TABLE `payments`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT;

--
-- AUTO_INCREMENT for table `restaurants`
--
ALTER TABLE `restaurants`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=9;

--
-- AUTO_INCREMENT for table `reviews`
--
ALTER TABLE `reviews`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT;

--
-- AUTO_INCREMENT for table `tracking`
--
ALTER TABLE `tracking`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT;

--
-- AUTO_INCREMENT for table `users`
--
ALTER TABLE `users`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=39;

--
-- AUTO_INCREMENT for table `vendors`
--
ALTER TABLE `vendors`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT;

--
-- Constraints for dumped tables
--

--
-- Constraints for table `carts`
--
ALTER TABLE `carts`
  ADD CONSTRAINT `carts_ibfk_1` FOREIGN KEY (`user_id`) REFERENCES `users` (`id`),
  ADD CONSTRAINT `carts_ibfk_2` FOREIGN KEY (`food_id`) REFERENCES `foods` (`id`);

--
-- Constraints for table `deliveries`
--
ALTER TABLE `deliveries`
  ADD CONSTRAINT `deliveries_ibfk_1` FOREIGN KEY (`order_id`) REFERENCES `orders` (`id`),
  ADD CONSTRAINT `deliveries_ibfk_2` FOREIGN KEY (`shipper_id`) REFERENCES `users` (`id`);

--
-- Constraints for table `fooddaily`
--
ALTER TABLE `fooddaily`
  ADD CONSTRAINT `fooddaily_ibfk_1` FOREIGN KEY (`food_id`) REFERENCES `foods` (`id`);

--
-- Constraints for table `foods`
--
ALTER TABLE `foods`
  ADD CONSTRAINT `foods_ibfk_1` FOREIGN KEY (`restaurant_id`) REFERENCES `restaurants` (`id`),
  ADD CONSTRAINT `foods_ibfk_2` FOREIGN KEY (`category_id`) REFERENCES `categories` (`id`);

--
-- Constraints for table `orders`
--
ALTER TABLE `orders`
  ADD CONSTRAINT `orders_ibfk_1` FOREIGN KEY (`user_id`) REFERENCES `users` (`id`),
  ADD CONSTRAINT `orders_ibfk_2` FOREIGN KEY (`shipper_id`) REFERENCES `users` (`id`),
  ADD CONSTRAINT `orders_ibfk_3` FOREIGN KEY (`restaurant_id`) REFERENCES `restaurants` (`id`);

--
-- Constraints for table `order_items`
--
ALTER TABLE `order_items`
  ADD CONSTRAINT `order_items_ibfk_1` FOREIGN KEY (`order_id`) REFERENCES `orders` (`id`),
  ADD CONSTRAINT `order_items_ibfk_2` FOREIGN KEY (`food_id`) REFERENCES `foods` (`id`);

--
-- Constraints for table `payments`
--
ALTER TABLE `payments`
  ADD CONSTRAINT `payments_ibfk_1` FOREIGN KEY (`order_id`) REFERENCES `orders` (`id`);

--
-- Constraints for table `restaurants`
--
ALTER TABLE `restaurants`
  ADD CONSTRAINT `restaurants_ibfk_1` FOREIGN KEY (`owner_id`) REFERENCES `users` (`id`);

--
-- Constraints for table `reviews`
--
ALTER TABLE `reviews`
  ADD CONSTRAINT `reviews_ibfk_1` FOREIGN KEY (`user_id`) REFERENCES `users` (`id`),
  ADD CONSTRAINT `reviews_ibfk_2` FOREIGN KEY (`food_id`) REFERENCES `foods` (`id`);

--
-- Constraints for table `tracking`
--
ALTER TABLE `tracking`
  ADD CONSTRAINT `tracking_ibfk_1` FOREIGN KEY (`order_id`) REFERENCES `orders` (`id`);

--
-- Constraints for table `vendors`
--
ALTER TABLE `vendors`
  ADD CONSTRAINT `vendors_ibfk_1` FOREIGN KEY (`user_id`) REFERENCES `users` (`id`);
COMMIT;

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
