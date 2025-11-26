-- phpMyAdmin SQL Dump
-- version 5.2.0
-- https://www.phpmyadmin.net/
--
-- Хост: 127.0.0.1:3306
-- Время создания: Окт 14 2025 г., 11:11
-- Версия сервера: 8.0.30
-- Версия PHP: 8.1.9

SET SQL_MODE = "NO_AUTO_VALUE_ON_ZERO";
START TRANSACTION;
SET time_zone = "+00:00";


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;

--
-- База данных: `formy$dmedu`
--

-- --------------------------------------------------------

--
-- Структура таблицы `auth_group`
--

CREATE TABLE `auth_group` (
  `id` int NOT NULL,
  `name` varchar(150) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb3;

--
-- Дамп данных таблицы `auth_group`
--

INSERT INTO `auth_group` (`id`, `name`) VALUES
(2, 'instructor'),
(1, 'student');

-- --------------------------------------------------------

--
-- Структура таблицы `auth_group_permissions`
--

CREATE TABLE `auth_group_permissions` (
  `id` bigint NOT NULL,
  `group_id` int NOT NULL,
  `permission_id` int NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb3;

-- --------------------------------------------------------

--
-- Структура таблицы `auth_permission`
--

CREATE TABLE `auth_permission` (
  `id` int NOT NULL,
  `name` varchar(255) NOT NULL,
  `content_type_id` int NOT NULL,
  `codename` varchar(100) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb3;

--
-- Дамп данных таблицы `auth_permission`
--

INSERT INTO `auth_permission` (`id`, `name`, `content_type_id`, `codename`) VALUES
(1, 'Can add log entry', 1, 'add_logentry'),
(2, 'Can change log entry', 1, 'change_logentry'),
(3, 'Can delete log entry', 1, 'delete_logentry'),
(4, 'Can view log entry', 1, 'view_logentry'),
(5, 'Can add permission', 2, 'add_permission'),
(6, 'Can change permission', 2, 'change_permission'),
(7, 'Can delete permission', 2, 'delete_permission'),
(8, 'Can view permission', 2, 'view_permission'),
(9, 'Can add group', 3, 'add_group'),
(10, 'Can change group', 3, 'change_group'),
(11, 'Can delete group', 3, 'delete_group'),
(12, 'Can view group', 3, 'view_group'),
(13, 'Can add user', 4, 'add_user'),
(14, 'Can change user', 4, 'change_user'),
(15, 'Can delete user', 4, 'delete_user'),
(16, 'Can view user', 4, 'view_user'),
(17, 'Can add content type', 5, 'add_contenttype'),
(18, 'Can change content type', 5, 'change_contenttype'),
(19, 'Can delete content type', 5, 'delete_contenttype'),
(20, 'Can view content type', 5, 'view_contenttype'),
(21, 'Can add session', 6, 'add_session'),
(22, 'Can change session', 6, 'change_session'),
(23, 'Can delete session', 6, 'delete_session'),
(24, 'Can view session', 6, 'view_session'),
(25, 'Can add course', 7, 'add_course'),
(26, 'Can change course', 7, 'change_course'),
(27, 'Can delete course', 7, 'delete_course'),
(28, 'Can view course', 7, 'view_course'),
(29, 'Can add student', 8, 'add_student'),
(30, 'Can change student', 8, 'change_student'),
(31, 'Can delete student', 8, 'delete_student'),
(32, 'Can view student', 8, 'view_student'),
(33, 'Can add enrollment', 9, 'add_enrollment'),
(34, 'Can change enrollment', 9, 'change_enrollment'),
(35, 'Can delete enrollment', 9, 'delete_enrollment'),
(36, 'Can view enrollment', 9, 'view_enrollment'),
(37, 'Can add instructor', 10, 'add_instructor'),
(38, 'Can change instructor', 10, 'change_instructor'),
(39, 'Can delete instructor', 10, 'delete_instructor'),
(40, 'Can view instructor', 10, 'view_instructor'),
(41, 'Can add module', 11, 'add_module'),
(42, 'Can change module', 11, 'change_module'),
(43, 'Can delete module', 11, 'delete_module'),
(44, 'Can view module', 11, 'view_module'),
(45, 'Can add question', 12, 'add_question'),
(46, 'Can change question', 12, 'change_question'),
(47, 'Can delete question', 12, 'delete_question'),
(48, 'Can view question', 12, 'view_question'),
(49, 'Can add report', 13, 'add_report'),
(50, 'Can change report', 13, 'change_report'),
(51, 'Can delete report', 13, 'delete_report'),
(52, 'Can view report', 13, 'view_report'),
(53, 'Can add result', 14, 'add_result'),
(54, 'Can change result', 14, 'change_result'),
(55, 'Can delete result', 14, 'delete_result'),
(56, 'Can view result', 14, 'view_result'),
(57, 'Can add role', 15, 'add_role'),
(58, 'Can change role', 15, 'change_role'),
(59, 'Can delete role', 15, 'delete_role'),
(60, 'Can view role', 15, 'view_role'),
(61, 'Can add submission', 16, 'add_submission'),
(62, 'Can change submission', 16, 'change_submission'),
(63, 'Can delete submission', 16, 'delete_submission'),
(64, 'Can view submission', 16, 'view_submission'),
(65, 'Can add test', 17, 'add_test'),
(66, 'Can change test', 17, 'change_test'),
(67, 'Can delete test', 17, 'delete_test'),
(68, 'Can view test', 17, 'view_test'),
(69, 'Can add answer', 18, 'add_answer'),
(70, 'Can change answer', 18, 'change_answer'),
(71, 'Can delete answer', 18, 'delete_answer'),
(72, 'Can view answer', 18, 'view_answer'),
(73, 'Can add contact message', 19, 'add_contactmessage'),
(74, 'Can change contact message', 19, 'change_contactmessage'),
(75, 'Can delete contact message', 19, 'delete_contactmessage'),
(76, 'Can view contact message', 19, 'view_contactmessage'),
(77, 'Can add choice', 20, 'add_choice'),
(78, 'Can change choice', 20, 'change_choice'),
(79, 'Can delete choice', 20, 'delete_choice'),
(80, 'Can view choice', 20, 'view_choice'),
(81, 'Can add custom user', 21, 'add_customuser'),
(82, 'Can change custom user', 21, 'change_customuser'),
(83, 'Can delete custom user', 21, 'delete_customuser'),
(84, 'Can view custom user', 21, 'view_customuser'),
(85, 'Can add student progress', 22, 'add_studentprogress'),
(86, 'Can change student progress', 22, 'change_studentprogress'),
(87, 'Can delete student progress', 22, 'delete_studentprogress'),
(88, 'Can view student progress', 22, 'view_studentprogress'),
(89, 'Can add lesson', 23, 'add_lesson'),
(90, 'Can change lesson', 23, 'change_lesson'),
(91, 'Can delete lesson', 23, 'delete_lesson'),
(92, 'Can view lesson', 23, 'view_lesson'),
(93, 'Can add learning path', 24, 'add_learningpath'),
(94, 'Can change learning path', 24, 'change_learningpath'),
(95, 'Can delete learning path', 24, 'delete_learningpath'),
(96, 'Can view learning path', 24, 'view_learningpath'),
(97, 'Can add learning topic', 25, 'add_learningtopic'),
(98, 'Can change learning topic', 25, 'change_learningtopic'),
(99, 'Can delete learning topic', 25, 'delete_learningtopic'),
(100, 'Can view learning topic', 25, 'view_learningtopic');

-- --------------------------------------------------------

--
-- Структура таблицы `auth_user`
--

CREATE TABLE `auth_user` (
  `id` int NOT NULL,
  `password` varchar(128) NOT NULL,
  `last_login` datetime(6) DEFAULT NULL,
  `is_superuser` tinyint(1) NOT NULL,
  `username` varchar(150) NOT NULL,
  `first_name` varchar(150) NOT NULL,
  `last_name` varchar(150) NOT NULL,
  `email` varchar(254) NOT NULL,
  `is_staff` tinyint(1) NOT NULL,
  `is_active` tinyint(1) NOT NULL,
  `date_joined` datetime(6) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb3;

--
-- Дамп данных таблицы `auth_user`
--

INSERT INTO `auth_user` (`id`, `password`, `last_login`, `is_superuser`, `username`, `first_name`, `last_name`, `email`, `is_staff`, `is_active`, `date_joined`) VALUES
(1, 'pbkdf2_sha256$600000$B4dDPxIMRS1R81tNbE9CHi$2nsfc90juwQ0DvGkILHN2xs7uRpcB0r8LKjbB6r8F6A=', '2025-08-29 12:38:15.371627', 1, 'user', '', '', '', 1, 1, '2025-08-06 20:36:01.000000'),
(2, 'pbkdf2_sha256$1000000$BJbyXx25HEGpvmrocYWcal$8HyBFvoKGam5CukGc1kzhFm/iNK4SaBS7mphyidIQs4=', '2025-10-11 02:45:27.637477', 0, 'petrov', '', '', '', 0, 1, '2025-08-07 13:00:01.000000'),
(3, 'pbkdf2_sha256$1000000$zuS9VtVv7SweQbwvu5ZeFZ$CmCTwLLZSij4X5chKFGRBlW0o7CFHQLzVC1bTRb+wQ4=', '2025-10-11 04:07:17.806946', 0, 'akuznetsov@uni.ru', '', '', 'akuznetsov@uni.ru', 0, 1, '2025-08-07 16:10:27.000000'),
(4, 'pbkdf2_sha256$1000000$LFFJ4LoMYGDO72nOfpj6dK$l6IeNHFfb7OK+myOT9co7byWdadkPBSKfsRC/Ub/2Gk=', NULL, 0, 'eorlova@uni.ru', '', '', 'eorlova@uni.ru', 0, 1, '2025-08-07 16:10:29.000000'),
(5, 'pbkdf2_sha256$1000000$0KNx9tZN263Lo0qHijWvQI$Jc9LVlRjfWaqn7eUqTCDo8d+cU452WTZP/tdVTeEopM=', '2025-10-11 03:17:15.460649', 0, 'instructor@muiv.ru', 'Иван', 'Преподавателев', 'instructor@muiv.ru', 0, 1, '2025-10-11 03:16:00.803701');

-- --------------------------------------------------------

--
-- Структура таблицы `auth_user_groups`
--

CREATE TABLE `auth_user_groups` (
  `id` bigint NOT NULL,
  `user_id` int NOT NULL,
  `group_id` int NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb3;

--
-- Дамп данных таблицы `auth_user_groups`
--

INSERT INTO `auth_user_groups` (`id`, `user_id`, `group_id`) VALUES
(4, 1, 2),
(3, 2, 2),
(1, 3, 1),
(2, 4, 1);

-- --------------------------------------------------------

--
-- Структура таблицы `auth_user_user_permissions`
--

CREATE TABLE `auth_user_user_permissions` (
  `id` bigint NOT NULL,
  `user_id` int NOT NULL,
  `permission_id` int NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb3;

-- --------------------------------------------------------

--
-- Структура таблицы `choice`
--

CREATE TABLE `choice` (
  `choice_id` varchar(36) COLLATE utf8mb4_general_ci NOT NULL,
  `text` longtext COLLATE utf8mb4_general_ci NOT NULL,
  `is_correct` tinyint(1) NOT NULL,
  `position` int NOT NULL,
  `question_id` varchar(36) COLLATE utf8mb4_general_ci NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- --------------------------------------------------------

--
-- Структура таблицы `course`
--

CREATE TABLE `course` (
  `course_id` varchar(36) COLLATE utf8mb4_general_ci NOT NULL,
  `title` varchar(100) COLLATE utf8mb4_general_ci NOT NULL,
  `description` longtext COLLATE utf8mb4_general_ci NOT NULL,
  `start_date` date NOT NULL,
  `end_date` date DEFAULT NULL,
  `credits` int NOT NULL,
  `status` varchar(20) COLLATE utf8mb4_general_ci NOT NULL,
  `instructor_id` bigint NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Дамп данных таблицы `course`
--

INSERT INTO `course` (`course_id`, `title`, `description`, `start_date`, `end_date`, `credits`, `status`, `instructor_id`) VALUES
('COURSE-001', 'Дискретная математика', 'Основы дискретной математики: множества, отношения, комбинаторика, графы. Курс предназначен для студентов IT-специальностей.', '2024-09-01', '2024-12-20', 4, 'open', 5),
('COURSE-002', 'Математическая логика', 'Изучение формальных логических систем, исчисление высказываний и предикатов, методы доказательств.', '2024-09-01', '2024-12-20', 3, 'open', 3),
('COURSE-003', 'Теория графов', 'Основные понятия теории графов, алгоритмы на графах, приложения в компьютерных науках.', '2024-09-01', '2024-12-20', 3, 'open', 5),
('COURSE-004', 'Комбинаторный анализ', 'Методы комбинаторного анализа, производящие функции, теория перечисления.', '2024-09-01', '2024-12-20', 2, 'open', 3),
('COURSE-005', 'Алгоритмы и структуры данных', 'Основные алгоритмы и структуры данных, анализ сложности, практическое применение.', '2024-09-01', '2024-12-20', 5, 'open', 4);

-- --------------------------------------------------------

--
-- Структура таблицы `custom_user`
--

CREATE TABLE `custom_user` (
  `id` bigint NOT NULL,
  `password` varchar(128) COLLATE utf8mb4_general_ci NOT NULL,
  `last_login` datetime(6) DEFAULT NULL,
  `is_superuser` tinyint(1) NOT NULL,
  `username` varchar(150) COLLATE utf8mb4_general_ci NOT NULL,
  `first_name` varchar(150) COLLATE utf8mb4_general_ci NOT NULL,
  `last_name` varchar(150) COLLATE utf8mb4_general_ci NOT NULL,
  `email` varchar(254) COLLATE utf8mb4_general_ci NOT NULL,
  `is_staff` tinyint(1) NOT NULL,
  `is_active` tinyint(1) NOT NULL,
  `date_joined` datetime(6) NOT NULL,
  `role` varchar(20) COLLATE utf8mb4_general_ci NOT NULL,
  `phone` varchar(20) COLLATE utf8mb4_general_ci NOT NULL,
  `department` varchar(100) COLLATE utf8mb4_general_ci NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Дамп данных таблицы `custom_user`
--

INSERT INTO `custom_user` (`id`, `password`, `last_login`, `is_superuser`, `username`, `first_name`, `last_name`, `email`, `is_staff`, `is_active`, `date_joined`, `role`, `phone`, `department`) VALUES
(1, 'pbkdf2_sha256$1000000$4MNh1RRxx2btFn1KXiEra2$IAtOdXiT4QKiYQJSIRnCHw/ZaSowCsGKOlSsHawPmXQ=', '2025-10-12 03:42:08.399511', 1, 'admin', 'Алексей', 'Петров', 'admin@muiv.ru', 1, 1, '2025-10-12 05:42:10.000000', 'admin', '+7-495-123-45-67', 'Администрация'),
(2, 'pbkdf2_sha256$1000000$nG1EFDBYK4hNgP1WXSy5m3$Hu8KF2F+l0w4RQuOqwIu102ZXN7UiBc3MR1BL1gIw/s=', '2025-10-14 08:04:52.994262', 1, 'director', 'Мария', 'Иванова', 'director@muiv.ru', 1, 1, '2025-10-12 05:42:10.000000', 'admin', '+7-495-123-45-68', 'Ректорат'),
(3, 'pbkdf2_sha256$1000000$yo4EcxuUKAzr20scHka2BG$IUbq1YPusVWYdNuWau7nYdou8+Zl7B422fKvUzc1dM4=', '2025-10-12 05:42:10.000000', 0, 'prof_smirnov', 'Сергей', 'Смирнов', 's.smirnov@muiv.ru', 0, 1, '2025-10-12 05:42:10.000000', 'instructor', '+7-495-123-45-69', 'Кафедра математики'),
(4, 'pbkdf2_sha256$1000000$IzMzHgO7UBdi2ygA7UMukk$RiNa9zlf05HkfGRKCVQwAlryAaVKnBBjoSnwxZPNAdw=', '2025-10-14 04:32:13.189358', 0, 'dr_kuznetsova', 'Ольга', 'Кузнецова', 'o.kuznetsova@muiv.ru', 0, 1, '2025-10-12 05:42:10.000000', 'instructor', '+7-495-123-45-70', 'Кафедра информатики'),
(5, 'pbkdf2_sha256$1000000$4CwpeaJGG1BAaJ07gJbLCF$yoDFDoaEoElCwidopVHOqDPIEW5Dx7G2oyeKOKh0FSU=', '2025-10-12 05:42:10.000000', 0, 'prof_vorobev', 'Дмитрий', 'Воробьев', 'd.vorobev@muiv.ru', 0, 1, '2025-10-12 05:42:10.000000', 'instructor', '+7-495-123-45-71', 'Кафедра дискретной математики'),
(6, 'pbkdf2_sha256$1000000$IXFHXZm79PpQUlDAjqaVUj$/8RDz3+BMNRjAIcyj8g0quS+L0wHfAZ8XTeNDsh6P7A=', '2025-10-14 03:49:02.175517', 0, 'student_ivanov', 'Иван', 'Иванов', 'i.ivanov@student.muiv.ru', 0, 1, '2025-10-12 05:42:10.000000', 'student', '+7-915-111-22-33', 'БИ-211'),
(7, 'pbkdf2_sha256$1000000$mgIEbzNwhGMXHbYjhSiYU6$zbRdeQwu1pac4ePjZX1zwDeO0jCZs87vx8hq1dO9/00=', '2025-10-12 05:42:10.000000', 0, 'student_petrova', 'Анна', 'Петрова', 'a.petrova@student.muiv.ru', 0, 1, '2025-10-12 05:42:10.000000', 'student', '+7-915-222-33-44', 'БИ-211'),
(8, 'pbkdf2_sha256$1000000$wQIqEfpbT7Y9Q4yqxlPnqr$e0CVn2CZdO+cmZY8OiQWGBvlczN6cNxHUvzbULsSA0E=', '2025-10-14 04:08:52.946329', 0, 'student_sidorov', 'Петр', 'Сидоров', 'p.sidorov@student.muiv.ru', 0, 1, '2025-10-12 05:42:10.000000', 'student', '+7-915-333-44-55', 'БИ-212'),
(9, 'pbkdf2_sha256$1000000$4hqfmK74xCiNvELDdZJegs$nhzqfnBEDJPDZ57wZfaYkr/NPi+bQRId7aQA434TZmo=', '2025-10-12 05:42:10.000000', 0, 'student_kuznetsova', 'Елена', 'Кузнецова', 'e.kuznetsova@student.muiv.ru', 0, 1, '2025-10-12 05:42:10.000000', 'student', '+7-915-444-55-66', 'БИ-212'),
(10, 'pbkdf2_sha256$1000000$JUMcM93JAIv7ApOKTdRQ4c$s/XLmeHJC5c6x+KQbUxHHDfxmneAoPeMqB3ARi/sDGA=', '2025-10-12 05:42:10.000000', 0, 'student_morozov', 'Александр', 'Морозов', 'a.morozov@student.muiv.ru', 0, 1, '2025-10-12 05:42:10.000000', 'student', '+7-915-555-66-77', 'БИ-213'),
(11, 'pbkdf2_sha256$1000000$NTppkXn0d4UoUuaQVoYp5B$rnaiidIIuaDo1hVva3MnbNl9IGXB/FqY7Xe1haRCvdQ=', '2025-10-12 05:42:10.000000', 0, 'student_volkova', 'Светлана', 'Волкова', 's.volkova@student.muiv.ru', 0, 1, '2025-10-12 05:42:10.000000', 'student', '+7-915-666-77-88', 'БИ-213'),
(12, 'pbkdf2_sha256$1000000$KRMFj9nDofZoy4ELV9CnTF$xwe8jeYJnPWwn8ii4DxWTn5Gg67s626OyYCf1mIX7YA=', '2025-10-12 05:42:10.000000', 0, 'student_fedorov', 'Михаил', 'Федоров', 'm.fedorov@student.muiv.ru', 0, 1, '2025-10-12 05:42:10.000000', 'student', '+7-915-777-88-99', 'БИ-211'),
(13, 'pbkdf2_sha256$1000000$93wafFE3TXI18SZQQYs3Vu$/NRKor8304iaXYbw9UyY29f1IhMXNsoaJYYGJ8YwfG0=', '2025-10-12 05:42:10.000000', 0, 'student_belova', 'Наталья', 'Белова', 'n.belova@student.muiv.ru', 0, 1, '2025-10-12 05:42:10.000000', 'student', '+7-915-888-99-00', 'БИ-212'),
(14, 'pbkdf2_sha256$1000000$754PHtO7RgvsxDVzUw0GDD$YPn83/AhQfJq3ylJ+uzkLLiIpSQJVNYcdf+XygCyTMM=', '2025-10-12 05:42:10.000000', 0, 'student_gusev', 'Андрей', 'Гусев', 'a.gusev@student.muiv.ru', 0, 1, '2025-10-12 05:42:10.000000', 'student', '+7-915-999-00-11', 'БИ-213'),
(15, 'pbkdf2_sha256$1000000$w0aNn4YKnVcXVvyFR2cE4k$ouBDboa9L4G+Zzl9v5OoSOBcKVmNq2nH7iwHeBm9qmM=', '2025-10-12 05:42:10.000000', 0, 'student_titova', 'Виктория', 'Титова', 'v.titova@student.muiv.ru', 0, 1, '2025-10-12 05:42:10.000000', 'student', '+7-915-000-11-22', 'БИ-211');

-- --------------------------------------------------------

--
-- Структура таблицы `custom_user_groups`
--

CREATE TABLE `custom_user_groups` (
  `id` bigint NOT NULL,
  `customuser_id` bigint NOT NULL,
  `group_id` int NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- --------------------------------------------------------

--
-- Структура таблицы `custom_user_user_permissions`
--

CREATE TABLE `custom_user_user_permissions` (
  `id` bigint NOT NULL,
  `customuser_id` bigint NOT NULL,
  `permission_id` int NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- --------------------------------------------------------

--
-- Структура таблицы `django_admin_log`
--

CREATE TABLE `django_admin_log` (
  `id` int NOT NULL,
  `action_time` datetime(6) NOT NULL,
  `object_id` longtext,
  `object_repr` varchar(200) NOT NULL,
  `action_flag` smallint UNSIGNED NOT NULL,
  `change_message` longtext NOT NULL,
  `content_type_id` int DEFAULT NULL,
  `user_id` int NOT NULL
) ;

--
-- Дамп данных таблицы `django_admin_log`
--

INSERT INTO `django_admin_log` (`id`, `action_time`, `object_id`, `object_repr`, `action_flag`, `change_message`, `content_type_id`, `user_id`) VALUES
(1, '2025-08-07 20:45:25.000000', '3', 'akuznetsov@uni.ru', 2, '[{\"changed\": {\"fields\": [\"Groups\"]}}]', 4, 1),
(2, '2025-08-07 20:45:35.000000', '4', 'eorlova@uni.ru', 2, '[{\"changed\": {\"fields\": [\"Groups\"]}}]', 4, 1),
(3, '2025-08-07 20:45:44.000000', '2', 'petrov', 2, '[{\"changed\": {\"fields\": [\"Groups\"]}}]', 4, 1),
(4, '2025-08-08 14:50:31.000000', '1', 'user', 2, '[{\"changed\": {\"fields\": [\"Groups\"]}}]', 4, 1),
(5, '2025-08-11 12:14:00.000000', '2', 'petrov', 2, '[{\"changed\": {\"fields\": [\"password\"]}}]', 4, 1);

-- --------------------------------------------------------

--
-- Структура таблицы `django_content_type`
--

CREATE TABLE `django_content_type` (
  `id` int NOT NULL,
  `app_label` varchar(100) NOT NULL,
  `model` varchar(100) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb3;

--
-- Дамп данных таблицы `django_content_type`
--

INSERT INTO `django_content_type` (`id`, `app_label`, `model`) VALUES
(1, 'admin', 'logentry'),
(3, 'auth', 'group'),
(2, 'auth', 'permission'),
(4, 'auth', 'user'),
(5, 'contenttypes', 'contenttype'),
(18, 'core', 'answer'),
(20, 'core', 'choice'),
(19, 'core', 'contactmessage'),
(7, 'core', 'course'),
(21, 'core', 'customuser'),
(9, 'core', 'enrollment'),
(10, 'core', 'instructor'),
(24, 'core', 'learningpath'),
(25, 'core', 'learningtopic'),
(23, 'core', 'lesson'),
(11, 'core', 'module'),
(12, 'core', 'question'),
(13, 'core', 'report'),
(14, 'core', 'result'),
(15, 'core', 'role'),
(8, 'core', 'student'),
(22, 'core', 'studentprogress'),
(16, 'core', 'submission'),
(17, 'core', 'test'),
(6, 'sessions', 'session');

-- --------------------------------------------------------

--
-- Структура таблицы `django_migrations`
--

CREATE TABLE `django_migrations` (
  `id` bigint NOT NULL,
  `app` varchar(255) NOT NULL,
  `name` varchar(255) NOT NULL,
  `applied` datetime(6) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb3;

--
-- Дамп данных таблицы `django_migrations`
--

INSERT INTO `django_migrations` (`id`, `app`, `name`, `applied`) VALUES
(1, 'contenttypes', '0001_initial', '2025-08-28 03:57:46.209052'),
(2, 'auth', '0001_initial', '2025-08-28 03:57:47.228623'),
(6, 'contenttypes', '0002_remove_content_type_name', '2025-08-28 03:57:47.576411'),
(7, 'auth', '0002_alter_permission_name_max_length', '2025-08-28 03:57:47.664466'),
(8, 'auth', '0003_alter_user_email_max_length', '2025-08-28 03:57:47.763299'),
(9, 'auth', '0004_alter_user_username_opts', '2025-08-28 03:57:47.777669'),
(10, 'auth', '0005_alter_user_last_login_null', '2025-08-28 03:57:47.873565'),
(11, 'auth', '0006_require_contenttypes_0002', '2025-08-28 03:57:47.884115'),
(12, 'auth', '0007_alter_validators_add_error_messages', '2025-08-28 03:57:47.915530'),
(13, 'auth', '0008_alter_user_username_max_length', '2025-08-28 03:57:48.036245'),
(14, 'auth', '0009_alter_user_last_name_max_length', '2025-08-28 03:57:48.143167'),
(15, 'auth', '0010_alter_group_name_max_length', '2025-08-28 03:57:48.259988'),
(16, 'auth', '0011_update_proxy_permissions', '2025-08-28 03:57:48.287011'),
(17, 'auth', '0012_alter_user_first_name_max_length', '2025-08-28 03:57:48.417111'),
(21, 'sessions', '0001_initial', '2025-08-28 03:57:48.877197'),
(28, 'core', '0001_initial', '2025-10-11 14:42:20.178809'),
(29, 'admin', '0001_initial', '2025-10-11 14:46:25.593433'),
(30, 'admin', '0002_logentry_remove_auto_add', '2025-10-11 14:46:25.596434'),
(31, 'admin', '0003_logentry_add_action_flag_choices', '2025-10-11 14:46:25.598431'),
(32, 'core', '0002_alter_enrollment_enrollment_id_and_more', '2025-10-12 03:56:24.940772'),
(33, 'core', '0003_question_correct_answer_alter_question_question_id_and_more', '2025-10-12 04:13:56.298370'),
(34, 'core', '0004_alter_choice_choice_id', '2025-10-12 05:03:34.412400'),
(35, 'core', '0005_recreate_report', '2025-10-12 06:43:20.761960'),
(36, 'core', '0006_alter_question_question_id_alter_report_title', '2025-10-12 13:51:06.387006'),
(37, 'core', '0007_learningtopic_lesson_learningpath_studentprogress', '2025-10-14 02:20:24.336314');

-- --------------------------------------------------------

--
-- Структура таблицы `django_session`
--

CREATE TABLE `django_session` (
  `session_key` varchar(40) NOT NULL,
  `session_data` longtext NOT NULL,
  `expire_date` datetime(6) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb3;

--
-- Дамп данных таблицы `django_session`
--

INSERT INTO `django_session` (`session_key`, `session_data`, `expire_date`) VALUES
('8513yc3qm187iy71cbb1qsn6uvelslgk', '.eJxVjDsOwjAQBe_iGln-rH-U9JzB2rUdHEC2FCcV4u4QKQW0b2bei0Xc1hq3UZY4Z3Zmip1-N8L0KG0H-Y7t1nnqbV1m4rvCDzr4tefyvBzu30HFUb81TYmcdd5kBG-1lMJrsNKEEIzxGaXHbA2ICYVNoJxMhAoKUAJNGpC9P8WcNzs:1v8a1c:5wGdCj6h_Ie44RgiXRMdjeB0hjvff68BhiFzYDXi2kk', '2025-10-28 08:04:52.996263'),
('9rrielxgq9d8y2xjbnlqdbbo0mhjj3h1', '.eJxVjDsOwjAQBe_iGln-rH-U9JzB2rUdHEC2FCcV4u4QKQW0b2bei0Xc1hq3UZY4Z3Zmip1-N8L0KG0H-Y7t1nnqbV1m4rvCDzr4tefyvBzu30HFUb81TYmcdd5kBG-1lMJrsNKEEIzxGaXHbA2ICYVNoJxMhAoKUAJNGpC9P8WcNzs:1v8a1c:5wGdCj6h_Ie44RgiXRMdjeB0hjvff68BhiFzYDXi2kk', '2025-10-28 08:04:52.746852'),
('hlqlhlunbl24u4jhjfzwcx5tqzbv0tfy', '.eJxVjMsOwiAQRf-FtSE8CgMu3fsNZGBAqgaS0q6M_65NutDtPefcFwu4rTVsIy9hJnZmkp1-t4jpkdsO6I7t1nnqbV3myHeFH3Twa6f8vBzu30HFUb-1B6-cNjGDA6tFwRK11ZDLZCHrVJwC4STi5EgqQrRGJS2peAFkTPHs_QHOVzeN:1v7myG:paMCWOkTq6GoFIjHDfFa2rJhRSRacxPzOvrP7utRZbU', '2025-10-26 03:42:08.401509'),
('o1akkx9eq37p2oh9bwrrdiagbr4lm01v', '.eJxVjMEOwiAQRP-FsyEUZEGP3vsNhGUXqRpISnsy_rtt0oNe5jDvzbxFiOtSwtp5DhOJqzDi9NthTE-uO6BHrPcmU6vLPKHcFXnQLsdG_Lod7t9Bib1sa06gkSKyASDnvM7AnLMZrDdgrGNEVDmrM1jLcXCo-UJOk1e4hQXx-QIIcThy:1uryh8:yA8Y3WvVvNKwCW2_SmMRBAivBCkr-MooFtGJEQJJ0bA', '2025-09-12 12:59:06.040622'),
('oli3qkcak4s0ek5r91vglvb4xzltf2hl', '.eJxVjMEOwiAQRP-FsyEUZEGP3vsNhGUXqRpISnsy_rtt0oNe5jDvzbxFiOtSwtp5DhOJqzDi9NthTE-uO6BHrPcmU6vLPKHcFXnQLsdG_Lod7t9Bib1sa06gkSKyASDnvM7AnLMZrDdgrGNEVDmrM1jLcXCo-UJOk1e4hQXx-QIIcThy:1usWe7:XTLwO7YddVrDANJWLxWqmXq5svbntmhnrsy5uBV4EQ8', '2025-09-14 01:14:15.824579');

-- --------------------------------------------------------

--
-- Структура таблицы `enrollment`
--

CREATE TABLE `enrollment` (
  `enrollment_id` varchar(36) COLLATE utf8mb4_general_ci NOT NULL,
  `enrollment_date` date NOT NULL,
  `completion_status` varchar(20) COLLATE utf8mb4_general_ci NOT NULL,
  `course_id` varchar(36) COLLATE utf8mb4_general_ci NOT NULL,
  `student_id` bigint NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Дамп данных таблицы `enrollment`
--

INSERT INTO `enrollment` (`enrollment_id`, `enrollment_date`, `completion_status`, `course_id`, `student_id`) VALUES
('ENRL-001-001', '2024-08-25', 'in_progress', 'COURSE-001', 6),
('ENRL-001-002', '2024-08-25', 'in_progress', 'COURSE-001', 7),
('ENRL-001-003', '2024-08-26', 'in_progress', 'COURSE-001', 8),
('ENRL-001-004', '2024-08-26', 'in_progress', 'COURSE-001', 9),
('ENRL-001-005', '2024-08-27', 'in_progress', 'COURSE-001', 10),
('ENRL-002-001', '2024-08-25', 'in_progress', 'COURSE-002', 11),
('ENRL-002-002', '2024-08-25', 'in_progress', 'COURSE-002', 12),
('ENRL-002-003', '2024-08-26', 'in_progress', 'COURSE-002', 13),
('ENRL-003-001', '2024-08-27', 'in_progress', 'COURSE-003', 14),
('ENRL-003-002', '2024-08-27', 'in_progress', 'COURSE-003', 15),
('ENRL-003-003', '2024-08-28', 'in_progress', 'COURSE-003', 6),
('ENRL-004-001', '2024-08-28', 'in_progress', 'COURSE-004', 7),
('ENRL-004-002', '2024-08-28', 'in_progress', 'COURSE-004', 8),
('ENRL-005-001', '2024-08-29', 'in_progress', 'COURSE-005', 9),
('ENRL-005-002', '2024-08-29', 'in_progress', 'COURSE-005', 10),
('ENRL-005-003', '2024-08-29', 'in_progress', 'COURSE-005', 11);

-- --------------------------------------------------------

--
-- Структура таблицы `instructor`
--

CREATE TABLE `instructor` (
  `user_id` bigint NOT NULL,
  `instructor_id` varchar(20) COLLATE utf8mb4_general_ci NOT NULL,
  `academic_degree` varchar(100) COLLATE utf8mb4_general_ci NOT NULL,
  `position` varchar(100) COLLATE utf8mb4_general_ci NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Дамп данных таблицы `instructor`
--

INSERT INTO `instructor` (`user_id`, `instructor_id`, `academic_degree`, `position`) VALUES
(3, 'INST-001', 'Доктор физико-математических наук', 'Профессор'),
(4, 'INST-002', 'Кандидат технических наук', 'Доцент'),
(5, 'INST-003', 'Кандидат физико-математических наук', 'Старший преподаватель');

-- --------------------------------------------------------

--
-- Структура таблицы `learning_path`
--

CREATE TABLE `learning_path` (
  `path_id` varchar(36) COLLATE utf8mb4_general_ci NOT NULL,
  `position` int NOT NULL,
  `course_id` varchar(36) COLLATE utf8mb4_general_ci NOT NULL,
  `topic_id` varchar(36) COLLATE utf8mb4_general_ci NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- --------------------------------------------------------

--
-- Структура таблицы `learning_topic`
--

CREATE TABLE `learning_topic` (
  `topic_id` varchar(36) COLLATE utf8mb4_general_ci NOT NULL,
  `title` varchar(200) COLLATE utf8mb4_general_ci NOT NULL,
  `description` longtext COLLATE utf8mb4_general_ci NOT NULL,
  `position` int NOT NULL,
  `estimated_hours` int NOT NULL,
  `is_active` tinyint(1) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Дамп данных таблицы `learning_topic`
--

INSERT INTO `learning_topic` (`topic_id`, `title`, `description`, `position`, `estimated_hours`, `is_active`) VALUES
('BASICS-001', 'Основы дискретной математики', 'Введение в дискретную математику: основные понятия, термины и области применения. Изучение фундаментальных концепций, которые лежат в основе компьютерных наук.', 1, 3, 1),
('BOOL-001', 'Булевы функции и схемы', 'Изучение булевых функций, их представлений и минимизации. Применение в проектировании цифровых схем и компьютерной архитектуре.', 5, 4, 1),
('COMB-001', 'Комбинаторика', 'Изучение комбинаторных методов: перестановки, сочетания, размещения. Решение комбинаторных задач и их применение в теории вероятностей.', 3, 5, 1),
('GRAPH-001', 'Теория графов', 'Изучение графов как математических моделей отношений. Алгоритмы на графах и их применение в компьютерных сетях, социальных науках и биологии.', 4, 6, 1),
('SETS-001', 'Теория множеств', 'Углубленное изучение теории множеств: операции, отношения, мощности множеств. Применение в компьютерных науках и базах данных.', 2, 4, 1);

-- --------------------------------------------------------

--
-- Структура таблицы `lesson`
--

CREATE TABLE `lesson` (
  `lesson_id` varchar(36) COLLATE utf8mb4_general_ci NOT NULL,
  `title` varchar(200) COLLATE utf8mb4_general_ci NOT NULL,
  `content` longtext COLLATE utf8mb4_general_ci NOT NULL,
  `lesson_type` varchar(20) COLLATE utf8mb4_general_ci NOT NULL,
  `duration_minutes` int NOT NULL,
  `position` int NOT NULL,
  `video_url` varchar(200) COLLATE utf8mb4_general_ci DEFAULT NULL,
  `resources` longtext COLLATE utf8mb4_general_ci NOT NULL,
  `is_published` tinyint(1) NOT NULL,
  `topic_id` varchar(36) COLLATE utf8mb4_general_ci NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Дамп данных таблицы `lesson`
--

INSERT INTO `lesson` (`lesson_id`, `title`, `content`, `lesson_type`, `duration_minutes`, `position`, `video_url`, `resources`, `is_published`, `topic_id`) VALUES
('LESSON-BASICS-001', 'Что такое дискретная математика?', '# Что такое дискретная математика?\n\nДискретная математика - это раздел математики, изучающий дискретные (отдельные, прерывные) структуры, в отличие от непрерывных структур, которые изучает математический анализ.\n\n## Основные характеристики:\n\n- **Дискретность**: объекты принимают отдельные, изолированные значения\n- **Конечность**: многие структуры имеют конечное число элементов  \n- **Алгоритмичность**: тесная связь с компьютерными науками и алгоритмами\n\n## Области применения:\n\n1. **Компьютерные науки** - алгоритмы, структуры данных\n2. **Криптография** - защита информации\n3. **Исследование операций** - оптимизация процессов\n4. **Биоинформатика** - анализ биологических данных\n\n## Пример дискретной структуры:\n\nРассмотрим множество студентов в группе. Это дискретная структура, потому что:\n- Студенты - отдельные объекты\n- Можно точно посчитать количество\n- Между студентами могут быть определены отношения (дружба, совместная работа)\n\nДискретная математика предоставляет инструменты для работы с такими структурами.', 'text', 25, 1, NULL, '', 1, 'BASICS-001'),
('LESSON-BASICS-002', 'Множества и их свойства', '# Множества и их свойства\n\nМножество - это фундаментальное понятие в математике, представляющее собой набор различных объектов, рассматриваемых как единое целое.\n\n## Основные понятия:\n\n### Элемент множества\nОбъект, входящий в множество. Обозначается: a ∈ A (a принадлежит A)\n\n### Пустое множество\nМножество, не содержащее элементов. Обозначается: ∅\n\n### Подмножество\nМножество A является подмножеством B, если все элементы A содержатся в B. Обозначается: A ⊆ B\n\n## Операции над множествами:\n\n### Объединение\nA ∪ B = {x | x ∈ A или x ∈ B}\n\n### Пересечение  \nA ∩ B = {x | x ∈ A и x ∈ B}\n\n### Разность\nA \\ B = {x | x ∈ A и x ∉ B}\n\n## Пример:\nПусть A = {1, 2, 3}, B = {2, 3, 4}\n- A ∪ B = {1, 2, 3, 4}\n- A ∩ B = {2, 3}\n- A \\ B = {1}\n- B \\ A = {4}\n\n## Свойства операций:\n\n1. **Коммутативность**: A ∪ B = B ∪ A, A ∩ B = B ∩ A\n2. **Ассоциативность**: (A ∪ B) ∪ C = A ∪ (B ∪ C)\n3. **Дистрибутивность**: A ∪ (B ∩ C) = (A ∪ B) ∩ (A ∪ C)', 'text', 35, 2, NULL, '## Дополнительные материалы:\n- [Теория множеств - Википедия](https://ru.wikipedia.org/wiki/Теория_множеств)\n- [Операции над множествами](https://ru.wikipedia.org/wiki/Операции_над_множествами)', 1, 'BASICS-001'),
('LESSON-BASICS-003', 'Булева алгебра и логические операции', '# Булева алгебра и логические операции\n\nБулева алгебра - раздел алгебры, изучающий высказывания и логические операции над ними.\n\n## Логические операции:\n\n### Конъюнкция (И)\nA ∧ B - истинно только когда оба высказывания истинны\n\n### Дизъюнкция (ИЛИ)  \nA ∨ B - истинно когда хотя бы одно высказывание истинно\n\n### Отрицание (НЕ)\n¬A - меняет значение высказывания на противоположное\n\n### Импликация (ЕСЛИ-ТО)\nA → B - ложь только когда A истинно, а B ложно\n\n### Эквивалентность (ТОГДА И ТОЛЬКО ТОГДА)\nA ↔ B - истинно когда оба высказывания имеют одинаковое значение\n\n## Таблицы истинности:\n\nТаблица, показывающая значения логического выражения при всех возможных значениях переменных.\n\n### Таблица для конъюнкции:\n| A | B | A ∧ B |\n|---|---|-------|\n| 0 | 0 |   0   |\n| 0 | 1 |   0   |\n| 1 | 0 |   0   |\n| 1 | 1 |   1   |\n\n### Законы булевой алгебры:\n\n1. **Закон исключенного третьего**: A ∨ ¬A = 1\n2. **Закон противоречия**: A ∧ ¬A = 0  \n3. **Законы де Моргана**: \n   - ¬(A ∧ B) = ¬A ∨ ¬B\n   - ¬(A ∨ B) = ¬A ∧ ¬B\n\n## Практический пример:\nРассмотрим высказывания:\n- P: \"Идет дождь\"\n- Q: \"Я беру зонт\"\n\nТогда P → Q означает: \"Если идет дождь, то я беру зонт\"', 'interactive', 40, 3, NULL, '## Практические задания:\n1. Постройте таблицу истинности для выражения: (A ∧ B) ∨ ¬C\n2. Упростите логическое выражение: ¬(A ∨ B) ∧ (A ∨ ¬B)\n3. Докажите один из законов де Моргана с помощью таблиц истинности', 1, 'BASICS-001'),
('LESSON-BOOL-001', 'Булевы функции и их свойства', '# Булевы функции и их свойства\n\nБулева функция - функция вида f: {0,1}ⁿ → {0,1}, отображающая набор булевых переменных в булево значение.\n\n## Представление булевых функций\n\n### Таблица истинности\nПолное перечисление значений функции для всех возможных наборов аргументов.\n\n### Алгебраические формы\n- Дизъюнктивная нормальная форма (ДНФ)\n- Конъюнктивная нормальная форма (КНФ)\n- Совершенные нормальные формы\n\n## Специальные классы функций\n\n### Линейные функции\nФункции, представимые в виде линейной комбинации переменных по модулю 2.\n\n### Монотонные функции\nФункции, сохраняющие отношение порядка на наборах переменных.\n\n### Самодвойственные функции\nФункции, удовлетворяющие условию f(x₁,...,xₙ) = ¬f(¬x₁,...,¬xₙ)\n\n## Замкнутые классы\n\n### Класс Поста\nСистема классов булевых функций, обладающих свойством замкнутости относительно суперпозиции.\n\n### Теорема Поста\nКритерий полноты системы булевых функций.\n\n## Пример:\nФункция f(x, y) = x ∧ y (конъюнкция):\n- Таблица истинности: (0,0)→0, (0,1)→0, (1,0)→0, (1,1)→1\n- ДНФ: x ∧ y\n- Принадлежит классу монотонных функций', 'text', 40, 1, NULL, '## Нормальные формы:\r\n- ДНФ (Дизъюнктивная нормальная форма)\r\n- КНФ (Конъюнктивная нормальная форма)\r\n- СДНФ (Совершенная ДНФ)\r\n- СКНФ (Совершенная КНФ)\r\n\r\n## Методы минимизации:\r\n- Метод Квайна-МакКласки\r\n- Карты Карно\r\n- Метод Петрика', 1, 'BOOL-001'),
('LESSON-COMB-001', 'Основные комбинаторные конфигурации', '# Основные комбинаторные конфигурации\n\nКомбинаторика изучает способы выбора и расположения элементов конечного множества.\n\n## Перестановки\n\nУпорядоченный набор из n различных элементов.\n\n### Число перестановок:\nPₙ = n! = 1 ⋅ 2 ⋅ 3 ⋅ ... ⋅ n\n\n## Размещения\n\nУпорядоченный набор из k различных элементов, выбранных из n элементов.\n\n### Число размещений:\nAₙᵏ = n! / (n-k)!\n\n## Сочетания\n\nНеупорядоченный набор из k различных элементов, выбранных из n элементов.\n\n### Число сочетаний:\nCₙᵏ = n! / (k!(n-k)!)\n\n## Комбинаторные принципы:\n\n### Правило суммы\nЕсли объект A можно выбрать m способами, а объект B - n способами, причем A и B не пересекаются, то выбрать A или B можно m + n способами.\n\n### Правило произведения  \nЕсли объект A можно выбрать m способами, и после каждого такого выбора объект B можно выбрать n способами, то выбор пары (A, B) можно сделать m × n способами.\n\n## Практический пример:\n**Задача**: В группе 20 студентов. Нужно выбрать 3 для участия в олимпиаде. Сколько существует способов?\n\n**Решение**: Порядок не важен, поэтому используем сочетания:\nC₂₀³ = 20! / (3!17!) = (20 × 19 × 18) / (3 × 2 × 1) = 1140 способов', 'practice', 45, 1, NULL, '## Формулы комбинаторики:\n- Перестановки: Pₙ = n!\n- Размещения: Aₙᵏ = n! / (n-k)!\n- Сочетания: Cₙᵏ = n! / (k!(n-k)!)\n\n## Задачи для решения:\n1. Сколькими способами можно рассадить 5 человек на 5 стульях?\n2. Сколько различных комитетов из 3 человек можно выбрать из 10 кандидатов?\n3. Сколько различных слов можно составить из букв слова \"МАТЕМАТИКА\"?', 1, 'COMB-001'),
('LESSON-COMB-002', 'Генерация комбинаторных объектов', '# Генерация комбинаторных объектов\n\nПрактические методы генерации комбинаторных конфигураций и их применение в программировании.\n\n## Генерация перестановок\n\n### Алгоритм Нарайаны\nЭффективный алгоритм генерации перестановок в лексикографическом порядке.\n\n### Рекурсивный подход\nГенерация всех перестановок с помощью рекурсии.\n\n## Генерация сочетаний\n\n### Бинарное представление\nКаждое сочетание можно представить как битовую маску.\n\n### Алгоритм Грей-кода\nГенерация сочетаний с минимальными изменениями.\n\n## Применение в программировании:\n\n### Задача о рюкзаке\nВыбор оптимального набора предметов с ограничением по весу.\n\n### Задача коммивояжера\nНахождение кратчайшего маршрута через все города.\n\n### Генетические алгоритмы\nИспользование комбинаторных методов в эволюционных алгоритмах.\n\n## Пример на Python:\n```python\n# Генерация всех перестановок\nimport itertools\n\nitems = [1, 2, 3]\npermutations = list(itertools.permutations(items))\nprint(f\"Все перестановки {items}: {permutations}\")\n\n# Генерация всех сочетаний по 2 элемента\ncombinations = list(itertools.combinations(items, 2))\nprint(f\"Все сочетания по 2 из {items}: {combinations}\")\n```', 'interactive', 50, 2, NULL, '## Алгоритмы для реализации:\r\n1. Алгоритм генерации перестановок в лексикографическом порядке\r\n2. Алгоритм генерации сочетаний с помощью битовых масок\r\n3. Решение задачи о рюкзаке методом динамического программирования\r\n\r\n## Дополнительные материалы:\r\n- [Combinatorial Algorithms](https://en.wikipedia.org/wiki/Combinatorial_algorithm)\r\n- [Python itertools module](https://docs.python.org/3/library/itertools.html)', 1, 'COMB-001'),
('LESSON-GRAPH-001', 'Введение в теорию графов', '# Введение в теорию графов\n\nГраф - математическая структура, моделирующая отношения между объектами.\n\n## Основные определения:\n\n### Граф\nG = (V, E), где:\n- V - множество вершин (узлов)\n- E - множество ребер (связей между вершинами)\n\n### Виды графов:\n\n1. **Неориентированный граф**: ребра не имеют направления\n2. **Ориентированный граф** (орграф): ребра имеют направление  \n3. **Взвешенный граф**: ребрам присвоены числовые веса\n4. **Простой граф**: без петель и кратных ребер\n\n## Пример графа:\n**Социальная сеть** можно представить как граф:\n- **Вершины**: пользователи\n- **Ребра**: дружеские связи\n- **Неориентированный**: дружба взаимна\n\n## Основные характеристики графов:\n\n### Степень вершины\nКоличество ребер, инцидентных вершине.\n\n### Путь\nПоследовательность вершин, где каждая следующая соединена ребром с предыдущей.\n\n### Цикл\nПуть, начинающийся и заканчивающийся в одной вершине.\n\n### Связность\nГраф связен, если между любыми двумя вершинами существует путь.\n\n## Матричное представление графов:\n\n### Матрица смежности\nКвадратная матрица, где элемент aᵢⱼ = 1, если есть ребро из i в j, и 0 в противном случае.', 'text', 35, 1, NULL, '## Основные понятия теории графов:\r\n- Вершина (узел)\r\n- Ребро (дуга)\r\n- Степень вершины\r\n- Путь и цикл\r\n- Связность\r\n\r\n## Визуализация графов:\r\n- [Graphviz](https://graphviz.org/) - инструмент для визуализации графов\r\n- [NetworkX](https://networkx.org/) - Python библиотека для работы с графами', 1, 'GRAPH-001'),
('LESSON-GRAPH-002', 'Алгоритмы на графах', '# Алгоритмы на графах\n\nОсновные алгоритмы для работы с графами и решения практических задач.\n\n## Поиск в ширину (BFS)\n\nАлгоритм обхода графа, который посещает все вершины на текущем уровне перед переходом на следующий.\n\n### Применение:\n- Нахождение кратчайшего пути в невзвешенном графе\n- Проверка связности графа\n- Построение spanning tree\n\n## Поиск в глубину (DFS)\n\nАлгоритм, который идет \"вглубь\" по одному пути, пока это возможно, затем возвращается.\n\n### Применение:\n- Поиск циклов в графе\n- Топологическая сортировка\n- Поиск компонент связности\n\n## Алгоритм Дейкстры\n\nАлгоритм нахождения кратчайшего пути во взвешенном графе с неотрицательными весами.\n\n### Сложность:\n- O((V+E) log V) при использовании кучи\n\n## Минимальное остовное дерево (алгоритм Краскала)\n\nНаходит подграф, который соединяет все вершины с минимальным суммарным весом ребер.\n\n### Применение:\n- Проектирование сетей (компьютерных, транспортных)\n- Кластеризация данных\n- Приближенные алгоритмы\n\n## Практическое применение:\n**Задача маршрутизации**: найти кратчайший путь между городами с учетом расстояний.\n\n**Решение**: города - вершины, дороги - ребра с весами (расстояния), алгоритм Дейкстры находит оптимальный маршрут.', 'interactive', 50, 2, NULL, '## Реализация алгоритмов на Python:\n\n```python\n# BFS (Поиск в ширину)\nfrom collections import deque\n\ndef bfs(graph, start):\n    visited = set()\n    queue = deque([start])\n    visited.add(start)\n    \n    while queue:\n        vertex = queue.popleft()\n        print(vertex, end=\" \")\n        \n        for neighbor in graph[vertex]:\n            if neighbor not in visited:\n                visited.add(neighbor)\n                queue.append(neighbor)\n\n# Пример использования\ngraph = {\n    \'A\': [\'B\', \'C\'],\n    \'B\': [\'A\', \'D\', \'E\'],\n    \'C\': [\'A\', \'F\'],\n    \'D\': [\'B\'],\n    \'E\': [\'B\', \'F\'],\n    \'F\': [\'C\', \'E\']\n}\n\nbfs(graph, \'A\')\n```', 1, 'GRAPH-001'),
('LESSON-SETS-001', 'Отношения между множествами', '# Отношения между множествами\n\nОтношение - фундаментальное понятие, определяющее связи между элементами множеств.\n\n## Бинарные отношения\n\nБинарное отношение между множествами A и B - это подмножество декартова произведения A × B.\n\n### Виды отношений:\n\n1. **Рефлексивное**: ∀a ∈ A: (a, a) ∈ R\n2. **Симметричное**: если (a, b) ∈ R, то (b, a) ∈ R  \n3. **Транзитивное**: если (a, b) ∈ R и (b, c) ∈ R, то (a, c) ∈ R\n4. **Антисимметричное**: если (a, b) ∈ R и (b, a) ∈ R, то a = b\n\n## Пример отношения:\nРассмотрим отношение \"быть делителем\" на множестве натуральных чисел:\n- **Рефлексивно**: любое число делит само себя\n- **Антисимметрично**: если a делит b и b делит a, то a = b\n- **Транзитивно**: если a делит b и b делит c, то a делит c\n\n## Отношения эквивалентности\n\nОтношение, являющееся рефлексивным, симметричным и транзитивным.\n\n### Классы эквивалентности\n\nДля отношения эквивалентности R на множестве A, класс эквивалентности элемента a ∈ A:\n[a] = {x ∈ A | (a, x) ∈ R}\n\n## Отношения порядка\n\nОтношение, являющееся рефлексивным, антисимметричным и транзитивным.\n\n### Частичный порядок\n\nОтношение, удовлетворяющее свойствам порядка, но не обязательно сравнивающее любые два элемента.\n\n### Линейный порядок\n\nЧастичный порядок, в котором любые два элемента сравнимы.', 'text', 30, 1, NULL, '## Дополнительные материалы:\r\n- [Бинарные отношения](https://ru.wikipedia.org/wiki/Бинарное_отношение)\r\n- [Отношение эквивалентности](https://ru.wikipedia.org/wiki/Отношение_эквивалентности)\r\n- [Отношение порядка](https://ru.wikipedia.org/wiki/Отношение_порядка)', 1, 'SETS-001'),
('LESSON-SETS-002', 'Мощность множеств и счетность', '# Мощность множеств и счетность\n\nМощность множества - это обобщение понятия количества элементов для бесконечных множеств.\n\n## Конечные и бесконечные множества\n\n### Конечное множество\nМножество, количество элементов которого можно выразить натуральным числом.\n\n### Бесконечное множество\nМножество, которое не является конечным.\n\n## Сравнение мощностей\n\nДва множества имеют одинаковую мощность, если между ними существует биекция (взаимно однозначное соответствие).\n\n### Счетные множества\nМножество называется счетным, если его элементы можно занумеровать натуральными числами.\n\n### Континуум\nМножество всех вещественных чисел имеет мощность континуума.\n\n## Теорема Кантора\n\nДля любого множества A мощность множества всех его подмножеств P(A) строго больше мощности A.\n\n### Применение:\n- Доказательство существования различных мощностей бесконечных множеств\n- Основа теории множеств\n\n## Примеры:\n- Множество натуральных чисел: счетное\n- Множество целых чисел: счетное  \n- Множество рациональных чисел: счетное\n- Множество вещественных чисел: континуум', 'text', 45, 2, NULL, '## Практические задания:\r\n1. Докажите, что множество целых чисел счетно\r\n2. Покажите, что интервал (0,1) имеет мощность континуума\r\n3. Объясните парадокс Рассела в наивной теории множеств', 1, 'SETS-001');

-- --------------------------------------------------------

--
-- Структура таблицы `module`
--

CREATE TABLE `module` (
  `module_id` varchar(36) COLLATE utf8mb4_general_ci NOT NULL,
  `title` varchar(100) COLLATE utf8mb4_general_ci NOT NULL,
  `description` longtext COLLATE utf8mb4_general_ci NOT NULL,
  `position` int NOT NULL,
  `release_date` date DEFAULT NULL,
  `estimated_duration` int DEFAULT NULL,
  `is_mandatory` tinyint(1) NOT NULL,
  `course_id` varchar(36) COLLATE utf8mb4_general_ci NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Дамп данных таблицы `module`
--

INSERT INTO `module` (`module_id`, `title`, `description`, `position`, `release_date`, `estimated_duration`, `is_mandatory`, `course_id`) VALUES
('MOD-001-01', 'Множества и операции', 'Основные понятия теории множеств, операции над множествами, диаграммы Венна.', 1, '2024-09-01', 12, 1, 'COURSE-001'),
('MOD-001-02', 'Бинарные отношения', 'Свойства бинарных отношений, отношения эквивалентности и порядка.', 2, '2024-09-15', 10, 1, 'COURSE-001'),
('MOD-001-03', 'Комбинаторика', 'Основные правила комбинаторики, сочетания, размещения, перестановки.', 3, '2024-10-01', 14, 1, 'COURSE-001'),
('MOD-001-04', 'Основы теории графов', 'Понятие графа, виды графов, матричное представление графов.', 4, '2024-10-20', 16, 1, 'COURSE-001'),
('MOD-002-01', 'Исчисление высказываний', 'Логические связки, таблицы истинности, законы логики.', 1, '2024-09-01', 10, 1, 'COURSE-002'),
('MOD-002-02', 'Исчисление предикатов', 'Кванторы, предикаты, формальные доказательства.', 2, '2024-09-20', 12, 1, 'COURSE-002'),
('MOD-002-03', 'Методы доказательств', 'Прямые и косвенные доказательства, математическая индукция.', 3, '2024-10-10', 8, 1, 'COURSE-002'),
('MOD-003-01', 'Основные определения', 'Вершины, ребра, степени, пути, циклы, связность.', 1, '2024-09-01', 8, 1, 'COURSE-003'),
('MOD-003-02', 'Деревья и их свойства', 'Определение дерева, остовные деревья, алгоритмы построения.', 2, '2024-09-15', 10, 1, 'COURSE-003'),
('MOD-003-03', 'Алгоритмы на графах', 'Поиск в ширину и глубину, алгоритмы Дейкстры и Флойда.', 3, '2024-10-01', 14, 1, 'COURSE-003'),
('MOD-004-01', 'Производящие функции', 'Определение и свойства производящих функций, примеры применения.', 1, '2024-09-01', 12, 1, 'COURSE-004'),
('MOD-004-02', 'Теория перечисления', 'Методы перечисления комбинаторных объектов.', 2, '2024-09-25', 10, 1, 'COURSE-004'),
('MOD-005-01', 'Сортировка и поиск', 'Алгоритмы сортировки, бинарный поиск, хеш-таблицы.', 1, '2024-09-01', 16, 1, 'COURSE-005'),
('MOD-005-02', 'Динамические структуры', 'Списки, стеки, очереди, деревья поиска.', 2, '2024-09-25', 14, 1, 'COURSE-005'),
('MOD-005-03', 'Алгоритмы на строках', 'Поиск подстрок, алгоритм Кнута-Морриса-Пратта.', 3, '2024-10-15', 12, 1, 'COURSE-005');

-- --------------------------------------------------------

--
-- Структура таблицы `question`
--

CREATE TABLE `question` (
  `question_id` varchar(36) COLLATE utf8mb4_general_ci NOT NULL,
  `text` longtext COLLATE utf8mb4_general_ci NOT NULL,
  `question_type` varchar(20) COLLATE utf8mb4_general_ci NOT NULL,
  `weight` int NOT NULL,
  `test_id` varchar(36) COLLATE utf8mb4_general_ci NOT NULL,
  `correct_answer` longtext COLLATE utf8mb4_general_ci
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Дамп данных таблицы `question`
--

INSERT INTO `question` (`question_id`, `text`, `question_type`, `weight`, `test_id`, `correct_answer`) VALUES
('11111111111111111111111111111111', 'Что такое множество?', 'text', 10, 'TEST-001-01', NULL),
('12345678901234567890123456789012', 'Что такое логическая связка?', 'text', 10, 'TEST-002-01', NULL),
('22222222222222222222222222222222', 'Какие операции определены над множествами?', 'multiple_choice', 15, 'TEST-001-01', NULL),
('23456789012345678901234567890123', 'Постройте таблицу истинности для импликации', 'text', 20, 'TEST-002-01', NULL),
('33333333333333333333333333333333', 'Что такое мощность множества?', 'text', 10, 'TEST-001-01', NULL),
('34567890123456789012345678901234', 'Какие законы логики вы знаете?', 'multiple_choice', 15, 'TEST-002-01', NULL),
('44444444444444444444444444444444', 'Приведите пример диаграммы Венна для трех множеств', 'text', 20, 'TEST-001-01', NULL),
('45678901234567890123456789012345', 'Что такое граф?', 'text', 10, 'TEST-003-01', NULL),
('55555555555555555555555555555555', 'Что такое декартово произведение множеств?', 'text', 15, 'TEST-001-01', NULL),
('56789012345678901234567890123456', 'Что такое степень вершины?', 'text', 15, 'TEST-003-01', NULL),
('56789012345678989012345678901234', 'Какая сложность у сортировки слиянием?', 'multiple_choice', 10, 'TEST-005-01', NULL),
('66666666666666666666666666666666', 'Сколько существует перестановок из 5 элементов?', 'multiple_choice', 20, 'TEST-001-03', NULL),
('67890123456789012345678901234567', 'Какие графы называются изоморфными?', 'text', 20, 'TEST-003-01', NULL),
('77777777777777777777777777777777', 'Что такое сочетания без повторений?', 'text', 15, 'TEST-001-03', NULL),
('78901234567890123456789012345678', 'Опишите алгоритм быстрой сортировки', 'text', 25, 'TEST-005-01', NULL),
('88888888888888888888888888888888', 'Решите задачу: сколькими способами можно выбрать 3 книги из 10?', 'text', 25, 'TEST-001-03', NULL),
('89012345678901234567890123456789', 'Что такое бинарный поиск?', 'text', 15, 'TEST-005-01', NULL),
('99999999999999999999999999999999', 'Что такое биномиальные коэффициенты?', 'text', 20, 'TEST-001-03', NULL),
('q-b0fe49-0001', 'Что такое дискретная математика?', 'text', 10, 'b0fe4970-1387-45eb-9979-b39f2463a654', NULL),
('q-b0fe49-0002', 'Какие основные разделы включает дискретная математика?', 'multiple_choice', 10, 'b0fe4970-1387-45eb-9979-b39f2463a654', NULL),
('q-b0fe49-0003', 'Что такое математическая логика?', 'text', 10, 'b0fe4970-1387-45eb-9979-b39f2463a654', NULL),
('q-b0fe49-0004', 'Дайте определение теории множеств', 'text', 10, 'b0fe4970-1387-45eb-9979-b39f2463a654', NULL),
('q-b0fe49-0005', 'Что такое комбинаторика?', 'text', 10, 'b0fe4970-1387-45eb-9979-b39f2463a654', NULL),
('q-b0fe49-0006', 'Определите понятие \"граф\" в дискретной математике', 'text', 10, 'b0fe4970-1387-45eb-9979-b39f2463a654', NULL),
('q-b0fe49-0007', 'Какие типы графов вы знаете?', 'multiple_choice', 10, 'b0fe4970-1387-45eb-9979-b39f2463a654', NULL),
('q-b0fe49-0008', 'Что такое теория алгоритмов?', 'text', 10, 'b0fe4970-1387-45eb-9979-b39f2463a654', NULL),
('q-b0fe49-0009', 'Дайте определение булевой алгебры', 'text', 10, 'b0fe4970-1387-45eb-9979-b39f2463a654', NULL),
('q-b0fe49-0010', 'Что изучает теория чисел в дискретном аспекте?', 'text', 10, 'b0fe4970-1387-45eb-9979-b39f2463a654', NULL),
('q-t00102-0001', 'Что такое бинарное отношение?', 'text', 10, 'TEST-001-02', NULL),
('q-t00102-0002', 'Какие свойства могут иметь бинарные отношения?', 'multiple_choice', 10, 'TEST-001-02', NULL),
('q-t00102-0003', 'Дайте определение рефлексивного отношения', 'text', 10, 'TEST-001-02', NULL),
('q-t00102-0004', 'Что такое симметричное отношение?', 'text', 10, 'TEST-001-02', NULL),
('q-t00102-0005', 'Определите транзитивное отношение', 'text', 10, 'TEST-001-02', NULL),
('q-t00102-0006', 'Что такое отношение эквивалентности?', 'text', 10, 'TEST-001-02', NULL),
('q-t00102-0007', 'Дайте определение отношения порядка', 'text', 10, 'TEST-001-02', NULL),
('q-t00102-0008', 'Что такое композиция отношений?', 'text', 10, 'TEST-001-02', NULL),
('q-t00102-0009', 'Какие операции можно выполнять над отношениями?', 'multiple_choice', 10, 'TEST-001-02', NULL),
('q-t00102-0010', 'Что такое замыкание отношения?', 'text', 10, 'TEST-001-02', NULL),
('q-t00104-0001', 'Что такое граф в теории графов?', 'text', 10, 'TEST-001-04', NULL),
('q-t00104-0002', 'Дайте определение вершины и ребра графа', 'text', 10, 'TEST-001-04', NULL),
('q-t00104-0003', 'Что такое степень вершины?', 'text', 10, 'TEST-001-04', NULL),
('q-t00104-0004', 'Какие графы называются изоморфными?', 'text', 10, 'TEST-001-04', NULL),
('q-t00104-0005', 'Что такое путь в графе?', 'text', 10, 'TEST-001-04', NULL),
('q-t00104-0006', 'Дайте определение цикла в графе', 'text', 10, 'TEST-001-04', NULL),
('q-t00104-0007', 'Что такое связный граф?', 'text', 10, 'TEST-001-04', NULL),
('q-t00104-0008', 'Какие деревья вы знаете?', 'multiple_choice', 10, 'TEST-001-04', NULL),
('q-t00104-0009', 'Что такое планарный граф?', 'text', 10, 'TEST-001-04', NULL),
('q-t00104-0010', 'Дайте определение эйлерова графа', 'text', 10, 'TEST-001-04', NULL),
('q-t00202-0001', 'Что такое исчисление предикатов?', 'text', 10, 'TEST-002-02', NULL),
('q-t00202-0002', 'Дайте определение предиката', 'text', 10, 'TEST-002-02', NULL),
('q-t00202-0003', 'Что такое кванторы в логике предикатов?', 'text', 10, 'TEST-002-02', NULL),
('q-t00202-0004', 'Какие кванторы вы знаете?', 'multiple_choice', 10, 'TEST-002-02', NULL),
('q-t00202-0005', 'Что такое область действия квантора?', 'text', 10, 'TEST-002-02', NULL),
('q-t00202-0006', 'Дайте определение свободной и связанной переменной', 'text', 10, 'TEST-002-02', NULL),
('q-t00202-0007', 'Что такое формула в исчислении предикатов?', 'text', 10, 'TEST-002-02', NULL),
('q-t00202-0008', 'Какие правила вывода используются в исчислении предикатов?', 'multiple_choice', 10, 'TEST-002-02', NULL),
('q-t00202-0009', 'Что такое унификация?', 'text', 10, 'TEST-002-02', NULL),
('q-t00202-0010', 'Дайте определение интерпретации в логике предикатов', 'text', 10, 'TEST-002-02', NULL),
('q-t00203-0001', 'Что такое математическое доказательство?', 'text', 10, 'TEST-002-03', NULL),
('q-t00203-0002', 'Какие методы доказательств вы знаете?', 'multiple_choice', 10, 'TEST-002-03', NULL),
('q-t00203-0003', 'Дайте определение прямого доказательства', 'text', 10, 'TEST-002-03', NULL),
('q-t00203-0004', 'Что такое доказательство от противного?', 'text', 10, 'TEST-002-03', NULL),
('q-t00203-0005', 'Объясните метод математической индукции', 'text', 10, 'TEST-002-03', NULL),
('q-t00203-0006', 'Что такое конструктивное доказательство?', 'text', 10, 'TEST-002-03', NULL),
('q-t00203-0007', 'Дайте определение контрпримера', 'text', 10, 'TEST-002-03', NULL),
('q-t00203-0008', 'Что такое доказательство существования?', 'text', 10, 'TEST-002-03', NULL),
('q-t00203-0009', 'Какие логические ошибки встречаются в доказательствах?', 'multiple_choice', 10, 'TEST-002-03', NULL),
('q-t00203-0010', 'Что такое аксиоматический метод?', 'text', 10, 'TEST-002-03', NULL),
('q-t00302-0001', 'Что такое дерево в теории графов?', 'text', 10, 'TEST-003-02', NULL),
('q-t00302-0002', 'Дайте определение корневого дерева', 'text', 10, 'TEST-003-02', NULL),
('q-t00302-0003', 'Что такое лист в дереве?', 'text', 10, 'TEST-003-02', NULL),
('q-t00302-0004', 'Какие виды обхода деревьев вы знаете?', 'multiple_choice', 10, 'TEST-003-02', NULL),
('q-t00302-0005', 'Что такое бинарное дерево?', 'text', 10, 'TEST-003-02', NULL),
('q-t00302-0006', 'Дайте определение сбалансированного дерева', 'text', 10, 'TEST-003-02', NULL),
('q-t00302-0007', 'Что такое дерево поиска?', 'text', 10, 'TEST-003-02', NULL),
('q-t00302-0008', 'Какие операции можно выполнять над деревьями?', 'multiple_choice', 10, 'TEST-003-02', NULL),
('q-t00302-0009', 'Что такое минимальное остовное дерево?', 'text', 10, 'TEST-003-02', NULL),
('q-t00302-0010', 'Дайте определение дерева решений', 'text', 10, 'TEST-003-02', NULL),
('q-t00303-0001', 'Что такое алгоритм на графах?', 'text', 10, 'TEST-003-03', NULL),
('q-t00303-0002', 'Опишите алгоритм поиска в ширину (BFS)', 'text', 10, 'TEST-003-03', NULL),
('q-t00303-0003', 'Опишите алгоритм поиска в глубину (DFS)', 'text', 10, 'TEST-003-03', NULL),
('q-t00303-0004', 'Что такое алгоритм Дейкстры?', 'text', 10, 'TEST-003-03', NULL),
('q-t00303-0005', 'Дайте определение алгоритма Прима', 'text', 10, 'TEST-003-03', NULL),
('q-t00303-0006', 'Что такое алгоритм Краскала?', 'text', 10, 'TEST-003-03', NULL),
('q-t00303-0007', 'Опишите алгоритм Флойда-Уоршелла', 'text', 10, 'TEST-003-03', NULL),
('q-t00303-0008', 'Какие алгоритмы используются для поиска компонент связности?', 'multiple_choice', 10, 'TEST-003-03', NULL),
('q-t00303-0009', 'Что такое топологическая сортировка?', 'text', 10, 'TEST-003-03', NULL),
('q-t00303-0010', 'Дайте определение эйлерова пути и цикла', 'text', 10, 'TEST-003-03', NULL),
('q-t00402-0001', 'Что такое теория перечисления?', 'text', 10, 'TEST-004-02', NULL),
('q-t00402-0002', 'Дайте определение производящей функции', 'text', 10, 'TEST-004-02', NULL),
('q-t00402-0003', 'Что такое принцип включения-исключения?', 'text', 10, 'TEST-004-02', NULL),
('q-t00402-0004', 'Какие методы перечисления вы знаете?', 'multiple_choice', 10, 'TEST-004-02', NULL),
('q-t00402-0005', 'Что такое рекуррентные соотношения?', 'text', 10, 'TEST-004-02', NULL),
('q-t00402-0006', 'Дайте определение чисел Каталана', 'text', 10, 'TEST-004-02', NULL),
('q-t00402-0007', 'Что такое разбиения чисел?', 'text', 10, 'TEST-004-02', NULL),
('q-t00402-0008', 'Какие комбинаторные тождества вы знаете?', 'multiple_choice', 10, 'TEST-004-02', NULL),
('q-t00402-0009', 'Что такое метод производящих функций?', 'text', 10, 'TEST-004-02', NULL),
('q-t00402-0010', 'Дайте определение полиномиальной теоремы', 'text', 10, 'TEST-004-02', NULL),
('q-t00502-0001', 'Что такое динамические структуры данных?', 'text', 10, 'TEST-005-02', NULL),
('q-t00502-0002', 'Дайте определение стека', 'text', 10, 'TEST-005-02', NULL),
('q-t00502-0003', 'Что такое очередь?', 'text', 10, 'TEST-005-02', NULL),
('q-t00502-0004', 'Опишите структуру \"связный список\"', 'text', 10, 'TEST-005-02', NULL),
('q-t00502-0005', 'Что такое двоичная куча?', 'text', 10, 'TEST-005-02', NULL),
('q-t00502-0006', 'Дайте определение хеш-таблицы', 'text', 10, 'TEST-005-02', NULL),
('q-t00502-0007', 'Что такое сбалансированные деревья поиска?', 'text', 10, 'TEST-005-02', NULL),
('q-t00502-0008', 'Какие операции поддерживают динамические структуры?', 'multiple_choice', 10, 'TEST-005-02', NULL),
('q-t00502-0009', 'Что такое красно-черное дерево?', 'text', 10, 'TEST-005-02', NULL),
('q-t00502-0010', 'Дайте определение B-дерева', 'text', 10, 'TEST-005-02', NULL);

-- --------------------------------------------------------

--
-- Структура таблицы `report`
--

CREATE TABLE `report` (
  `report_id` varchar(36) COLLATE utf8mb4_general_ci NOT NULL,
  `title` varchar(255) COLLATE utf8mb4_general_ci NOT NULL,
  `report_type` varchar(20) COLLATE utf8mb4_general_ci NOT NULL,
  `format` varchar(10) COLLATE utf8mb4_general_ci NOT NULL,
  `generated_at` datetime(6) NOT NULL,
  `file_path` varchar(255) COLLATE utf8mb4_general_ci DEFAULT NULL,
  `course_id` varchar(36) COLLATE utf8mb4_general_ci DEFAULT NULL,
  `generated_by_id` bigint NOT NULL,
  `student_id` bigint DEFAULT NULL,
  `test_id` varchar(36) COLLATE utf8mb4_general_ci DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Дамп данных таблицы `report`
--

INSERT INTO `report` (`report_id`, `title`, `report_type`, `format`, `generated_at`, `file_path`, `course_id`, `generated_by_id`, `student_id`, `test_id`) VALUES
('3315bff7-9487-4190-8918-e4ee7c7c7f0c', 'Системный отчет 12.10.2025', 'system', 'docx', '2025-10-12 07:43:29.355554', 'reports\\system_report_20251012_154329.docx', NULL, 2, NULL, NULL),
('481836ba-19fe-4406-8747-5879909e7856', 'Отчет по тесту: Тест по теории множеств', 'test', 'xlsx', '2025-10-12 11:27:05.399739', 'reports\\test_report_TEST-001-01_20251012_192705.xlsx', NULL, 2, NULL, 'TEST-001-01'),
('5c0a1fba-0c78-4603-9c67-64dba40af255', 'Отчет по студенту: Михаил Федоров', 'student', 'docx', '2025-10-12 09:52:36.444315', 'reports\\student_report_STU-2023-007_20251012_175236.docx', NULL, 2, 12, NULL),
('a2604e8d-aadb-4dcc-ae85-0a490a9b8969', 'Отчет по курсу: Дискретная математика', 'course', 'docx', '2025-10-12 11:14:42.751001', 'reports\\course_report_COURSE-001_20251012_191442.docx', 'COURSE-001', 2, NULL, NULL),
('dac3fa3d-f6b2-4bcd-b2f3-9548a3bc128d', 'Системный отчет 12.10.2025', 'system', 'csv', '2025-10-12 11:16:06.147564', 'reports\\system_report_20251012_191606.csv', NULL, 2, NULL, NULL),
('REP-001', 'Отчет по курсу: Дискретная математика', 'course', 'pdf', '2024-10-15 10:00:00.000000', '/media/reports/course_001_20241015.pdf', 'COURSE-001', 1, NULL, NULL),
('REP-002', 'Статистика успеваемости: Математическая логика', 'course', 'xlsx', '2024-10-16 14:30:00.000000', '/media/reports/course_002_20241016.xlsx', 'COURSE-002', 3, NULL, NULL),
('REP-003', 'Анализ прогресса: Теория графов', 'course', 'docx', '2024-10-17 09:15:00.000000', '/media/reports/course_003_20241017.docx', 'COURSE-003', 4, NULL, NULL),
('REP-004', 'Отчет по студенту: Иван Иванов', 'student', 'pdf', '2024-10-18 11:20:00.000000', '/media/reports/student_6_20241018.pdf', NULL, 3, 6, NULL),
('REP-005', 'Успеваемость: Анна Петрова', 'student', 'xlsx', '2024-10-19 16:45:00.000000', '/media/reports/student_7_20241019.xlsx', NULL, 4, 7, NULL),
('REP-006', 'Результаты теста: Тест по теории множеств', 'test', 'pdf', '2024-10-20 13:10:00.000000', '/media/reports/test_001_20241020.pdf', NULL, 3, NULL, 'TEST-001-01'),
('REP-007', 'Анализ теста: Тест по исчислению высказываний', 'test', 'csv', '2024-10-21 15:30:00.000000', '/media/reports/test_002_20241021.csv', NULL, 4, NULL, 'TEST-002-01'),
('REP-008', 'Системный отчет: Общая статистика', 'system', 'pdf', '2024-10-22 08:00:00.000000', '/media/reports/system_overview_20241022.pdf', NULL, 1, NULL, NULL),
('REP-009', 'Отчет по активности пользователей', 'system', 'xlsx', '2024-10-23 12:00:00.000000', '/media/reports/system_activity_20241023.xlsx', NULL, 1, NULL, NULL),
('REP-010', 'Отчет по успеваемости за октябрь 2024', 'system', 'pdf', '2024-10-24 10:00:00.000000', '/media/reports/system_performance_20241024.pdf', NULL, 2, NULL, NULL);

-- --------------------------------------------------------

--
-- Структура таблицы `result`
--

CREATE TABLE `result` (
  `result_id` varchar(36) COLLATE utf8mb4_general_ci NOT NULL,
  `score` int NOT NULL,
  `feedback` longtext COLLATE utf8mb4_general_ci NOT NULL,
  `graded_at` datetime(6) NOT NULL,
  `submission_id` varchar(36) COLLATE utf8mb4_general_ci NOT NULL,
  `instructor_id` bigint NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Дамп данных таблицы `result`
--

INSERT INTO `result` (`result_id`, `score`, `feedback`, `graded_at`, `submission_id`, `instructor_id`) VALUES
('d83b4304e91b4661b7377db50d259c61', 79, 'Автоматическая проверка', '2025-10-12 03:10:25.045642', '1a5772b2a0a94cdcb5df2ae4c1bf092f', 5),
('RES-001-001', 85, 'Хорошие ответы, но нужно более точно определять понятия', '2024-09-11 14:00:00.000000', 'SUBM-001-001', 5),
('RES-001-002', 78, 'Неплохо, но есть ошибки в определении операций', '2024-09-11 15:30:00.000000', 'SUBM-001-002', 5),
('RES-001-003', 92, 'Отличная работа! Все понятия раскрыты верно', '2024-09-12 09:00:00.000000', 'SUBM-001-003', 5),
('RES-002-001', 91, 'Отличное понимание логических связок', '2024-09-13 10:00:00.000000', 'SUBM-002-001', 3),
('RES-003-001', 88, 'Хорошее понимание комбинаторных формул', '2024-10-06 11:00:00.000000', 'SUBM-003-001', 5),
('RES-003-002', 76, 'Есть ошибки в расчетах, нужно повторить формулы', '2024-10-06 12:30:00.000000', 'SUBM-003-002', 5),
('RES-005-001', 82, 'Хорошо, но нужно более детально описывать алгоритмы', '2024-09-22 14:00:00.000000', 'SUBM-005-001', 4),
('RES-005-002', 79, 'Понимание есть, но есть неточности в описании', '2024-09-22 15:30:00.000000', 'SUBM-005-002', 4);

-- --------------------------------------------------------

--
-- Структура таблицы `student`
--

CREATE TABLE `student` (
  `user_id` bigint NOT NULL,
  `student_id` varchar(20) COLLATE utf8mb4_general_ci NOT NULL,
  `enrollment_year` int NOT NULL,
  `group` varchar(20) COLLATE utf8mb4_general_ci NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Дамп данных таблицы `student`
--

INSERT INTO `student` (`user_id`, `student_id`, `enrollment_year`, `group`) VALUES
(6, 'STU-2023-001', 2023, 'БИ-211'),
(7, 'STU-2023-002', 2023, 'БИ-211'),
(8, 'STU-2023-003', 2023, 'БИ-212'),
(9, 'STU-2023-004', 2023, 'БИ-212'),
(10, 'STU-2023-005', 2023, 'БИ-213'),
(11, 'STU-2023-006', 2023, 'БИ-213'),
(12, 'STU-2023-007', 2023, 'БИ-211'),
(13, 'STU-2023-008', 2023, 'БИ-212'),
(14, 'STU-2023-009', 2023, 'БИ-213'),
(15, 'STU-2023-010', 2023, 'БИ-211');

-- --------------------------------------------------------

--
-- Структура таблицы `student_progress`
--

CREATE TABLE `student_progress` (
  `progress_id` varchar(36) COLLATE utf8mb4_general_ci NOT NULL,
  `completed` tinyint(1) NOT NULL,
  `completed_at` datetime(6) DEFAULT NULL,
  `time_spent_minutes` int NOT NULL,
  `score` int DEFAULT NULL,
  `notes` longtext COLLATE utf8mb4_general_ci NOT NULL,
  `lesson_id` varchar(36) COLLATE utf8mb4_general_ci NOT NULL,
  `student_id` bigint NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Дамп данных таблицы `student_progress`
--

INSERT INTO `student_progress` (`progress_id`, `completed`, `completed_at`, `time_spent_minutes`, `score`, `notes`, `lesson_id`, `student_id`) VALUES
('041a3aba-b7d7-472b-85bd-8649f379af5d', 1, '2025-10-14 04:09:13.483982', 0, NULL, '', 'LESSON-SETS-001', 8),
('7d150bcd-b8c5-4079-b306-9d02d666ab2c', 0, NULL, 0, NULL, '', 'LESSON-SETS-002', 8);

-- --------------------------------------------------------

--
-- Структура таблицы `submission`
--

CREATE TABLE `submission` (
  `submission_id` varchar(36) COLLATE utf8mb4_general_ci NOT NULL,
  `submission_time` datetime(6) NOT NULL,
  `answer_data` longtext COLLATE utf8mb4_general_ci NOT NULL,
  `attempt_number` int NOT NULL,
  `status` varchar(20) COLLATE utf8mb4_general_ci NOT NULL,
  `test_id` varchar(36) COLLATE utf8mb4_general_ci NOT NULL,
  `student_id` bigint NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Дамп данных таблицы `submission`
--

INSERT INTO `submission` (`submission_id`, `submission_time`, `answer_data`, `attempt_number`, `status`, `test_id`, `student_id`) VALUES
('1a5772b2a0a94cdcb5df2ae4c1bf092f', '2025-10-12 03:10:25.039634', '{\"question_77777777-7777-7777-7777-777777777777\": \"\", \"question_88888888-8888-8888-8888-888888888888\": \"\", \"question_99999999-9999-9999-9999-999999999999\": \"\"}', 1, 'graded', 'TEST-001-03', 6),
('2bbf9d51-5a82-41c0-8524-5514445f7faf', '2025-10-12 12:52:27.156572', '\n        Ответ студента на теоретический вопрос:\n        \n        Дискретная математика изучает структуры, которые являются \n        принципиально дискретными, в отличие от непрерывных. Основные \n        разделы включают теорию множеств, комбинаторику, теорию графов \n        и математическую логику.\n        \n        Главное отличие дискретных структур в том, что они состоят \n        из отдельных, изолированных элементов, а не образуют непрерывное \n        множество.\n        ', 1, 'submitted', 'b0fe4970-1387-45eb-9979-b39f2463a654', 6),
('61bb3b58-d7fc-4b1b-a93d-4ee8b597b655', '2025-10-13 13:57:29.878416', '{\"question_q-t00102-0001\": \"Вариант ответа\", \"question_q-t00102-0002\": \"3\", \"question_q-t00102-0003\": \"Вариант ответа\", \"question_q-t00102-0004\": \"Вариант ответа\", \"question_q-t00102-0005\": \"Вариант ответа\", \"question_q-t00102-0006\": \"Вариант ответа\", \"question_q-t00102-0007\": \"Вариант ответа\", \"question_q-t00102-0008\": \"Вариант ответа\", \"question_q-t00102-0009\": \"1\", \"question_q-t00102-0010\": \"Вариант ответа\"}', 1, 'submitted', 'TEST-001-02', 8),
('ff0cbbf1-2fc2-4082-95fa-0d7a2926c2af', '2025-10-13 13:07:17.467115', '{\"q-b0fe49-0001\": \"\\u0412\\u0430\\u0440\\u0438\\u0430\\u043d\\u0442 \\u043e\\u0442\\u0432\\u0435\\u0442\\u0430\", \"q-b0fe49-0002\": \"3\", \"q-b0fe49-0003\": \"\\u0412\\u0430\\u0440\\u0438\\u0430\\u043d\\u0442 \\u043e\\u0442\\u0432\\u0435\\u0442\\u0430\", \"q-b0fe49-0004\": \"\\u0412\\u0430\\u0440\\u0438\\u0430\\u043d\\u0442 \\u043e\\u0442\\u0432\\u0435\\u0442\\u0430\", \"q-b0fe49-0005\": \"\\u0412\\u0430\\u0440\\u0438\\u0430\\u043d\\u0442 \\u043e\\u0442\\u0432\\u0435\\u0442\\u0430\", \"q-b0fe49-0006\": \"\\u0412\\u0430\\u0440\\u0438\\u0430\\u043d\\u0442 \\u043e\\u0442\\u0432\\u0435\\u0442\\u0430\", \"q-b0fe49-0007\": \"2\", \"q-b0fe49-0008\": \"\\u0412\\u0430\\u0440\\u0438\\u0430\\u043d\\u0442 \\u043e\\u0442\\u0432\\u0435\\u0442\\u0430\", \"q-b0fe49-0009\": \"\\u0412\\u0430\\u0440\\u0438\\u0430\\u043d\\u0442 \\u043e\\u0442\\u0432\\u0435\\u0442\\u0430\", \"q-b0fe49-0010\": \"\\u0412\\u0430\\u0440\\u0438\\u0430\\u043d\\u0442 \\u043e\\u0442\\u0432\\u0435\\u0442\\u0430\"}', 1, 'submitted', 'b0fe4970-1387-45eb-9979-b39f2463a654', 8),
('SUBM-001-001', '2024-09-10 10:00:00.000000', '{\"q1\": \"Множество - это совокупность различных объектов...\", \"q2\": \"A\", \"q3\": \"85\", \"q4\": \"pending\"}', 1, 'submitted', 'TEST-001-01', 6),
('SUBM-001-002', '2024-09-10 11:30:00.000000', '{\"q1\": \"Множество представляет собой...\", \"q2\": \"B\", \"q3\": \"78\", \"q4\": \"pending\"}', 1, 'submitted', 'TEST-001-01', 7),
('SUBM-001-003', '2024-09-11 09:15:00.000000', '{\"q1\": \"Определение множества...\", \"q2\": \"A\", \"q3\": \"92\", \"q4\": \"pending\"}', 1, 'submitted', 'TEST-001-01', 8),
('SUBM-002-001', '2024-09-12 13:00:00.000000', '{\"q1\": \"Логическая связка - это...\", \"q2\": \"Таблица строится так...\", \"q3\": \"A,B,D\"}', 1, 'submitted', 'TEST-002-01', 11),
('SUBM-003-001', '2024-10-05 14:20:00.000000', '{\"q1\": \"C\", \"q2\": \"Сочетания без повторений - это...\", \"q3\": \"120\", \"q4\": \"pending\"}', 1, 'submitted', 'TEST-001-03', 6),
('SUBM-003-002', '2024-10-05 15:45:00.000000', '{\"q1\": \"B\", \"q2\": \"Это выборка элементов...\", \"q3\": \"110\", \"q4\": \"pending\"}', 1, 'submitted', 'TEST-001-03', 7),
('SUBM-005-001', '2024-09-20 16:30:00.000000', '{\"q1\": \"Быстрая сортировка работает...\", \"q2\": \"Бинарный поиск - это...\", \"q3\": \"C\"}', 1, 'submitted', 'TEST-005-01', 9),
('SUBM-005-002', '2024-09-21 10:15:00.000000', '{\"q1\": \"Алгоритм быстрой сортировки...\", \"q2\": \"Поиск в отсортированном массиве...\", \"q3\": \"B\"}', 1, 'submitted', 'TEST-005-01', 10);

-- --------------------------------------------------------

--
-- Структура таблицы `test`
--

CREATE TABLE `test` (
  `test_id` varchar(36) COLLATE utf8mb4_general_ci NOT NULL,
  `title` varchar(100) COLLATE utf8mb4_general_ci NOT NULL,
  `test_type` varchar(20) COLLATE utf8mb4_general_ci NOT NULL,
  `max_score` int NOT NULL,
  `duration` int DEFAULT NULL,
  `attempts_allowed` int NOT NULL,
  `passing_score` int NOT NULL,
  `module_id` varchar(36) COLLATE utf8mb4_general_ci NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Дамп данных таблицы `test`
--

INSERT INTO `test` (`test_id`, `title`, `test_type`, `max_score`, `duration`, `attempts_allowed`, `passing_score`, `module_id`) VALUES
('b0fe4970-1387-45eb-9979-b39f2463a654', 'Ручной тест по дискретной математике', 'manual', 100, 60, 1, 60, 'MOD-001-01'),
('TEST-001-01', 'Тест по теории множеств', 'auto', 100, 45, 2, 60, 'MOD-001-01'),
('TEST-001-02', 'Контрольная по бинарным отношениям', 'manual', 100, 60, 1, 60, 'MOD-001-02'),
('TEST-001-03', 'Тест по комбинаторике', 'auto', 100, 50, 2, 65, 'MOD-001-03'),
('TEST-001-04', 'Экзамен по основам теории графов', 'manual', 100, 90, 1, 70, 'MOD-001-04'),
('TEST-002-01', 'Тест по исчислению высказываний', 'auto', 100, 40, 2, 60, 'MOD-002-01'),
('TEST-002-02', 'Контрольная по исчислению предикатов', 'manual', 100, 60, 1, 65, 'MOD-002-02'),
('TEST-002-03', 'Зачет по методам доказательств', 'manual', 100, 45, 1, 60, 'MOD-002-03'),
('TEST-003-01', 'Тест по основным определениям', 'auto', 100, 30, 3, 55, 'MOD-003-01'),
('TEST-003-02', 'Контрольная по деревьям', 'manual', 100, 50, 1, 60, 'MOD-003-02'),
('TEST-003-03', 'Экзамен по алгоритмам на графах', 'manual', 100, 75, 1, 70, 'MOD-003-03'),
('TEST-004-01', 'Тест по производящим функциям', 'auto', 100, 45, 2, 60, 'MOD-004-01'),
('TEST-004-02', 'Зачет по теории перечисления', 'manual', 100, 60, 1, 60, 'MOD-004-02'),
('TEST-005-01', 'Тест по сортировке и поиску', 'auto', 100, 50, 2, 65, 'MOD-005-01'),
('TEST-005-02', 'Контрольная по динамическим структурам', 'manual', 100, 60, 1, 60, 'MOD-005-02'),
('TEST-005-03', 'Тест по алгоритмам на строках', 'auto', 100, 40, 2, 60, 'MOD-005-03');

--
-- Индексы сохранённых таблиц
--

--
-- Индексы таблицы `auth_group`
--
ALTER TABLE `auth_group`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `name` (`name`);

--
-- Индексы таблицы `auth_group_permissions`
--
ALTER TABLE `auth_group_permissions`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `auth_group_permissions_group_id_permission_id_0cd325b0_uniq` (`group_id`,`permission_id`),
  ADD KEY `auth_group_permissio_permission_id_84c5c92e_fk_auth_perm` (`permission_id`);

--
-- Индексы таблицы `auth_permission`
--
ALTER TABLE `auth_permission`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `auth_permission_content_type_id_codename_01ab375a_uniq` (`content_type_id`,`codename`);

--
-- Индексы таблицы `auth_user`
--
ALTER TABLE `auth_user`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `username` (`username`);

--
-- Индексы таблицы `auth_user_groups`
--
ALTER TABLE `auth_user_groups`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `auth_user_groups_user_id_group_id_94350c0c_uniq` (`user_id`,`group_id`),
  ADD KEY `auth_user_groups_group_id_97559544_fk_auth_group_id` (`group_id`);

--
-- Индексы таблицы `auth_user_user_permissions`
--
ALTER TABLE `auth_user_user_permissions`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `auth_user_user_permissions_user_id_permission_id_14a6b632_uniq` (`user_id`,`permission_id`),
  ADD KEY `auth_user_user_permi_permission_id_1fbb5f2c_fk_auth_perm` (`permission_id`);

--
-- Индексы таблицы `choice`
--
ALTER TABLE `choice`
  ADD PRIMARY KEY (`choice_id`),
  ADD KEY `choice_question_id_e43e1f7f_fk` (`question_id`);

--
-- Индексы таблицы `course`
--
ALTER TABLE `course`
  ADD PRIMARY KEY (`course_id`),
  ADD KEY `course_instructor_id_c59c935f_fk_instructor_user_id` (`instructor_id`);

--
-- Индексы таблицы `custom_user`
--
ALTER TABLE `custom_user`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `username` (`username`);

--
-- Индексы таблицы `custom_user_groups`
--
ALTER TABLE `custom_user_groups`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `custom_user_groups_customuser_id_group_id_ea14f886_uniq` (`customuser_id`,`group_id`),
  ADD KEY `custom_user_groups_group_id_02874f21_fk_auth_group_id` (`group_id`);

--
-- Индексы таблицы `custom_user_user_permissions`
--
ALTER TABLE `custom_user_user_permissions`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `custom_user_user_permiss_customuser_id_permission_f9232336_uniq` (`customuser_id`,`permission_id`),
  ADD KEY `custom_user_user_per_permission_id_f82b5e3f_fk_auth_perm` (`permission_id`);

--
-- Индексы таблицы `django_admin_log`
--
ALTER TABLE `django_admin_log`
  ADD PRIMARY KEY (`id`),
  ADD KEY `django_admin_log_content_type_id_c4bce8eb_fk_django_co` (`content_type_id`),
  ADD KEY `django_admin_log_user_id_c564eba6_fk_auth_user_id` (`user_id`);

--
-- Индексы таблицы `django_content_type`
--
ALTER TABLE `django_content_type`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `django_content_type_app_label_model_76bd3d3b_uniq` (`app_label`,`model`);

--
-- Индексы таблицы `django_migrations`
--
ALTER TABLE `django_migrations`
  ADD PRIMARY KEY (`id`);

--
-- Индексы таблицы `django_session`
--
ALTER TABLE `django_session`
  ADD PRIMARY KEY (`session_key`),
  ADD KEY `django_session_expire_date_a5c62663` (`expire_date`);

--
-- Индексы таблицы `enrollment`
--
ALTER TABLE `enrollment`
  ADD PRIMARY KEY (`enrollment_id`),
  ADD KEY `enrollment_course_id_82c44e2e_fk_course_course_id` (`course_id`),
  ADD KEY `enrollment_student_id_75934c6f_fk_student_user_id` (`student_id`);

--
-- Индексы таблицы `instructor`
--
ALTER TABLE `instructor`
  ADD PRIMARY KEY (`user_id`),
  ADD UNIQUE KEY `instructor_id` (`instructor_id`);

--
-- Индексы таблицы `learning_path`
--
ALTER TABLE `learning_path`
  ADD PRIMARY KEY (`path_id`),
  ADD UNIQUE KEY `learning_path_course_id_topic_id_e3294ede_uniq` (`course_id`,`topic_id`),
  ADD KEY `learning_path_topic_id_17544dc6_fk_learning_topic_topic_id` (`topic_id`);

--
-- Индексы таблицы `learning_topic`
--
ALTER TABLE `learning_topic`
  ADD PRIMARY KEY (`topic_id`);

--
-- Индексы таблицы `lesson`
--
ALTER TABLE `lesson`
  ADD PRIMARY KEY (`lesson_id`),
  ADD KEY `lesson_topic_id_6dc4ebc5_fk_learning_topic_topic_id` (`topic_id`);

--
-- Индексы таблицы `module`
--
ALTER TABLE `module`
  ADD PRIMARY KEY (`module_id`),
  ADD KEY `module_course_id_14c62bd5_fk_course_course_id` (`course_id`);

--
-- Индексы таблицы `question`
--
ALTER TABLE `question`
  ADD PRIMARY KEY (`question_id`),
  ADD KEY `question_test_id_6c277152_fk_test_test_id` (`test_id`);

--
-- Индексы таблицы `report`
--
ALTER TABLE `report`
  ADD PRIMARY KEY (`report_id`),
  ADD KEY `report_course_id_dbb27453_fk_course_course_id` (`course_id`),
  ADD KEY `report_generated_by_id_56877108_fk_custom_user_id` (`generated_by_id`),
  ADD KEY `report_student_id_c0e9dc01_fk_student_user_id` (`student_id`),
  ADD KEY `report_test_id_0ddb9bc1_fk_test_test_id` (`test_id`);

--
-- Индексы таблицы `result`
--
ALTER TABLE `result`
  ADD PRIMARY KEY (`result_id`),
  ADD UNIQUE KEY `submission_id` (`submission_id`),
  ADD KEY `result_instructor_id_d3d99c81_fk_instructor_user_id` (`instructor_id`);

--
-- Индексы таблицы `student`
--
ALTER TABLE `student`
  ADD PRIMARY KEY (`user_id`),
  ADD UNIQUE KEY `student_id` (`student_id`);

--
-- Индексы таблицы `student_progress`
--
ALTER TABLE `student_progress`
  ADD PRIMARY KEY (`progress_id`),
  ADD UNIQUE KEY `student_progress_student_id_lesson_id_061e5128_uniq` (`student_id`,`lesson_id`),
  ADD KEY `student_progress_lesson_id_c1bfc725_fk_lesson_lesson_id` (`lesson_id`);

--
-- Индексы таблицы `submission`
--
ALTER TABLE `submission`
  ADD PRIMARY KEY (`submission_id`),
  ADD KEY `submission_test_id_df46b9dd_fk_test_test_id` (`test_id`),
  ADD KEY `submission_student_id_f3521df4_fk_student_user_id` (`student_id`);

--
-- Индексы таблицы `test`
--
ALTER TABLE `test`
  ADD PRIMARY KEY (`test_id`),
  ADD KEY `test_module_id_c20b9a78_fk_module_module_id` (`module_id`);

--
-- AUTO_INCREMENT для сохранённых таблиц
--

--
-- AUTO_INCREMENT для таблицы `auth_group`
--
ALTER TABLE `auth_group`
  MODIFY `id` int NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=3;

--
-- AUTO_INCREMENT для таблицы `auth_group_permissions`
--
ALTER TABLE `auth_group_permissions`
  MODIFY `id` bigint NOT NULL AUTO_INCREMENT;

--
-- AUTO_INCREMENT для таблицы `auth_permission`
--
ALTER TABLE `auth_permission`
  MODIFY `id` int NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=101;

--
-- AUTO_INCREMENT для таблицы `auth_user`
--
ALTER TABLE `auth_user`
  MODIFY `id` int NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=6;

--
-- AUTO_INCREMENT для таблицы `auth_user_groups`
--
ALTER TABLE `auth_user_groups`
  MODIFY `id` bigint NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=5;

--
-- AUTO_INCREMENT для таблицы `auth_user_user_permissions`
--
ALTER TABLE `auth_user_user_permissions`
  MODIFY `id` bigint NOT NULL AUTO_INCREMENT;

--
-- AUTO_INCREMENT для таблицы `custom_user`
--
ALTER TABLE `custom_user`
  MODIFY `id` bigint NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=16;

--
-- AUTO_INCREMENT для таблицы `custom_user_groups`
--
ALTER TABLE `custom_user_groups`
  MODIFY `id` bigint NOT NULL AUTO_INCREMENT;

--
-- AUTO_INCREMENT для таблицы `custom_user_user_permissions`
--
ALTER TABLE `custom_user_user_permissions`
  MODIFY `id` bigint NOT NULL AUTO_INCREMENT;

--
-- AUTO_INCREMENT для таблицы `django_admin_log`
--
ALTER TABLE `django_admin_log`
  MODIFY `id` int NOT NULL AUTO_INCREMENT;

--
-- AUTO_INCREMENT для таблицы `django_content_type`
--
ALTER TABLE `django_content_type`
  MODIFY `id` int NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=26;

--
-- AUTO_INCREMENT для таблицы `django_migrations`
--
ALTER TABLE `django_migrations`
  MODIFY `id` bigint NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=38;

--
-- Ограничения внешнего ключа сохраненных таблиц
--

--
-- Ограничения внешнего ключа таблицы `auth_group_permissions`
--
ALTER TABLE `auth_group_permissions`
  ADD CONSTRAINT `auth_group_permissio_permission_id_84c5c92e_fk_auth_perm` FOREIGN KEY (`permission_id`) REFERENCES `auth_permission` (`id`),
  ADD CONSTRAINT `auth_group_permissions_group_id_b120cbf9_fk_auth_group_id` FOREIGN KEY (`group_id`) REFERENCES `auth_group` (`id`);

--
-- Ограничения внешнего ключа таблицы `auth_permission`
--
ALTER TABLE `auth_permission`
  ADD CONSTRAINT `auth_permission_content_type_id_2f476e4b_fk_django_co` FOREIGN KEY (`content_type_id`) REFERENCES `django_content_type` (`id`);

--
-- Ограничения внешнего ключа таблицы `auth_user_groups`
--
ALTER TABLE `auth_user_groups`
  ADD CONSTRAINT `auth_user_groups_group_id_97559544_fk_auth_group_id` FOREIGN KEY (`group_id`) REFERENCES `auth_group` (`id`),
  ADD CONSTRAINT `auth_user_groups_user_id_6a12ed8b_fk_auth_user_id` FOREIGN KEY (`user_id`) REFERENCES `auth_user` (`id`);

--
-- Ограничения внешнего ключа таблицы `auth_user_user_permissions`
--
ALTER TABLE `auth_user_user_permissions`
  ADD CONSTRAINT `auth_user_user_permi_permission_id_1fbb5f2c_fk_auth_perm` FOREIGN KEY (`permission_id`) REFERENCES `auth_permission` (`id`),
  ADD CONSTRAINT `auth_user_user_permissions_user_id_a95ead1b_fk_auth_user_id` FOREIGN KEY (`user_id`) REFERENCES `auth_user` (`id`);

--
-- Ограничения внешнего ключа таблицы `choice`
--
ALTER TABLE `choice`
  ADD CONSTRAINT `choice_question_id_e43e1f7f_fk` FOREIGN KEY (`question_id`) REFERENCES `question` (`question_id`);

--
-- Ограничения внешнего ключа таблицы `course`
--
ALTER TABLE `course`
  ADD CONSTRAINT `course_instructor_id_c59c935f_fk_instructor_user_id` FOREIGN KEY (`instructor_id`) REFERENCES `instructor` (`user_id`);

--
-- Ограничения внешнего ключа таблицы `custom_user_groups`
--
ALTER TABLE `custom_user_groups`
  ADD CONSTRAINT `custom_user_groups_customuser_id_8e3d0338_fk_custom_user_id` FOREIGN KEY (`customuser_id`) REFERENCES `custom_user` (`id`),
  ADD CONSTRAINT `custom_user_groups_group_id_02874f21_fk_auth_group_id` FOREIGN KEY (`group_id`) REFERENCES `auth_group` (`id`);

--
-- Ограничения внешнего ключа таблицы `custom_user_user_permissions`
--
ALTER TABLE `custom_user_user_permissions`
  ADD CONSTRAINT `custom_user_user_per_customuser_id_ec2da4cb_fk_custom_us` FOREIGN KEY (`customuser_id`) REFERENCES `custom_user` (`id`),
  ADD CONSTRAINT `custom_user_user_per_permission_id_f82b5e3f_fk_auth_perm` FOREIGN KEY (`permission_id`) REFERENCES `auth_permission` (`id`);

--
-- Ограничения внешнего ключа таблицы `django_admin_log`
--
ALTER TABLE `django_admin_log`
  ADD CONSTRAINT `django_admin_log_content_type_id_c4bce8eb_fk_django_co` FOREIGN KEY (`content_type_id`) REFERENCES `django_content_type` (`id`),
  ADD CONSTRAINT `django_admin_log_user_id_c564eba6_fk_auth_user_id` FOREIGN KEY (`user_id`) REFERENCES `auth_user` (`id`);

--
-- Ограничения внешнего ключа таблицы `enrollment`
--
ALTER TABLE `enrollment`
  ADD CONSTRAINT `enrollment_course_id_82c44e2e_fk_course_course_id` FOREIGN KEY (`course_id`) REFERENCES `course` (`course_id`),
  ADD CONSTRAINT `enrollment_student_id_75934c6f_fk_student_user_id` FOREIGN KEY (`student_id`) REFERENCES `student` (`user_id`);

--
-- Ограничения внешнего ключа таблицы `instructor`
--
ALTER TABLE `instructor`
  ADD CONSTRAINT `instructor_user_id_4f34f9dd_fk_custom_user_id` FOREIGN KEY (`user_id`) REFERENCES `custom_user` (`id`);

--
-- Ограничения внешнего ключа таблицы `learning_path`
--
ALTER TABLE `learning_path`
  ADD CONSTRAINT `learning_path_course_id_5d6c5989_fk_course_course_id` FOREIGN KEY (`course_id`) REFERENCES `course` (`course_id`),
  ADD CONSTRAINT `learning_path_topic_id_17544dc6_fk_learning_topic_topic_id` FOREIGN KEY (`topic_id`) REFERENCES `learning_topic` (`topic_id`);

--
-- Ограничения внешнего ключа таблицы `lesson`
--
ALTER TABLE `lesson`
  ADD CONSTRAINT `lesson_topic_id_6dc4ebc5_fk_learning_topic_topic_id` FOREIGN KEY (`topic_id`) REFERENCES `learning_topic` (`topic_id`);

--
-- Ограничения внешнего ключа таблицы `module`
--
ALTER TABLE `module`
  ADD CONSTRAINT `module_course_id_14c62bd5_fk_course_course_id` FOREIGN KEY (`course_id`) REFERENCES `course` (`course_id`);

--
-- Ограничения внешнего ключа таблицы `question`
--
ALTER TABLE `question`
  ADD CONSTRAINT `question_test_id_6c277152_fk_test_test_id` FOREIGN KEY (`test_id`) REFERENCES `test` (`test_id`);

--
-- Ограничения внешнего ключа таблицы `report`
--
ALTER TABLE `report`
  ADD CONSTRAINT `report_course_id_dbb27453_fk_course_course_id` FOREIGN KEY (`course_id`) REFERENCES `course` (`course_id`),
  ADD CONSTRAINT `report_generated_by_id_56877108_fk_custom_user_id` FOREIGN KEY (`generated_by_id`) REFERENCES `custom_user` (`id`),
  ADD CONSTRAINT `report_student_id_c0e9dc01_fk_student_user_id` FOREIGN KEY (`student_id`) REFERENCES `student` (`user_id`),
  ADD CONSTRAINT `report_test_id_0ddb9bc1_fk_test_test_id` FOREIGN KEY (`test_id`) REFERENCES `test` (`test_id`);

--
-- Ограничения внешнего ключа таблицы `result`
--
ALTER TABLE `result`
  ADD CONSTRAINT `result_instructor_id_d3d99c81_fk_instructor_user_id` FOREIGN KEY (`instructor_id`) REFERENCES `instructor` (`user_id`),
  ADD CONSTRAINT `result_submission_id_d527c2dd_fk` FOREIGN KEY (`submission_id`) REFERENCES `submission` (`submission_id`);

--
-- Ограничения внешнего ключа таблицы `student`
--
ALTER TABLE `student`
  ADD CONSTRAINT `student_user_id_dcc2526f_fk_custom_user_id` FOREIGN KEY (`user_id`) REFERENCES `custom_user` (`id`);

--
-- Ограничения внешнего ключа таблицы `student_progress`
--
ALTER TABLE `student_progress`
  ADD CONSTRAINT `student_progress_lesson_id_c1bfc725_fk_lesson_lesson_id` FOREIGN KEY (`lesson_id`) REFERENCES `lesson` (`lesson_id`),
  ADD CONSTRAINT `student_progress_student_id_623241f9_fk_student_user_id` FOREIGN KEY (`student_id`) REFERENCES `student` (`user_id`);

--
-- Ограничения внешнего ключа таблицы `submission`
--
ALTER TABLE `submission`
  ADD CONSTRAINT `submission_student_id_f3521df4_fk_student_user_id` FOREIGN KEY (`student_id`) REFERENCES `student` (`user_id`),
  ADD CONSTRAINT `submission_test_id_df46b9dd_fk_test_test_id` FOREIGN KEY (`test_id`) REFERENCES `test` (`test_id`);

--
-- Ограничения внешнего ключа таблицы `test`
--
ALTER TABLE `test`
  ADD CONSTRAINT `test_module_id_c20b9a78_fk_module_module_id` FOREIGN KEY (`module_id`) REFERENCES `module` (`module_id`);
COMMIT;

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
