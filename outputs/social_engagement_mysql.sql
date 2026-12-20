CREATE DATABASE IF NOT EXISTS social_engagement;
USE social_engagement;

DROP TABLE IF EXISTS comments_tagged;
DROP TABLE IF EXISTS posts;

CREATE TABLE posts (
    post_id VARCHAR(20) PRIMARY KEY,
    creator VARCHAR(50),
    platform VARCHAR(30),
    content_type VARCHAR(30),
    format VARCHAR(30),
    post_date DATE,
    post_time VARCHAR(10),
    topic VARCHAR(50),
    hook VARCHAR(50),
    duration_sec INT,
    caption_words INT,
    views INT,
    reach INT,
    likes INT,
    comments INT,
    saves INT,
    shares INT,
    avg_watch_time_sec FLOAT,
    skip_rate_pct FLOAT,
    follows INT
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

CREATE TABLE comments_tagged (
    id INT AUTO_INCREMENT PRIMARY KEY,
    post_id VARCHAR(20),
    comment_text TEXT,
    predicted_label VARCHAR(20)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

INSERT INTO posts VALUES ('B01', 'creator_B', 'Instagram', 'Reel', 'Short', '2026-12-01', '18:00', 'Wedding', 'Visual', 25, 10, 13153, 7794, 634, 1, 13, 31, 15.0, 41.9, 2);
INSERT INTO posts VALUES ('B02', 'creator_B', 'Instagram', 'Reel', 'Short', '2026-12-02', '19:00', 'Wedding', 'Visual', 25, 10, 33811, 25767, 1100, 6, 28, 55, 11.0, 35.6, 8);
INSERT INTO posts VALUES ('B03', 'creator_B', 'Instagram', 'Reel', 'Short', '2026-12-03', '20:00', 'Wedding', 'Visual', 25, 10, 43038, 26851, 2800, 19, 44, 267, 12.0, 49.6, 24);
INSERT INTO posts VALUES ('B04', 'creator_B', 'Instagram', 'Reel', 'Short', '2026-12-04', '19:30', 'Wedding', 'Text', 25, 10, 46824, 36021, 1900, 8, 157, 205, 13.0, NULL, 13);
INSERT INTO posts VALUES ('B05', 'creator_B', 'Instagram', 'Reel', 'Short', '2026-12-05', '18:30', 'Devotional', 'Visual', 25, 10, 41098, 23879, 2900, 20, 79, 344, 12.0, 52.5, 14);
INSERT INTO posts VALUES ('B06', 'creator_B', 'Instagram', 'Reel', 'Short', '2026-12-06', '20:30', 'Wedding', 'Visual', 25, 10, 208129, 77367, 8500, 8, 478, 504, 14.0, 39.2, 16);
INSERT INTO posts VALUES ('B07', 'creator_B', 'Instagram', 'Reel', 'Short', '2026-12-07', '21:00', 'Haldi', 'Visual', 25, 10, 198231, 22332, 11300, 9, 1700, 5900, 13.0, 34.2, 12);
INSERT INTO posts VALUES ('B08', 'creator_B', 'Instagram', 'Reel', 'Short', '2026-12-08', '19:00', 'Event', 'Visual', 25, 10, 44242, 28180, 2400, 8, 126, 157, 12.0, NULL, 8);
INSERT INTO posts VALUES ('B09', 'creator_B', 'Instagram', 'Reel', 'Short', '2026-12-09', '20:00', 'Wedding', 'Text', 30, 10, 3024437, 2407438, 63100, 45, 5200, 23800, 23.0, 25.4, 124);
INSERT INTO posts VALUES ('B10', 'creator_B', 'Instagram', 'Reel', 'Short', '2026-12-10', '18:00', 'Fashion', 'Visual', 15, 10, 467394, 378488, 37200, 122, 2700, 13900, 7.0, NULL, 194);
INSERT INTO posts VALUES ('B11', 'creator_B', 'Instagram', 'Reel', 'Short', '2026-12-11', '19:30', 'Wedding', 'Text', 25, 10, 471727, 460336, 24300, 13, 1400, 2900, NULL, 33.9, 43);
INSERT INTO posts VALUES ('B12', 'creator_B', 'Instagram', 'Reel', 'Short', '2026-12-12', '09:00', 'Devotional', 'Visual', 15, 10, 174041, 140051, 25900, 51, 1200, 1400, 6.0, 47.1, 99);

INSERT INTO comments_tagged (post_id, comment_text, predicted_label) VALUES ('B01', '✨💖', 'No');
INSERT INTO comments_tagged (post_id, comment_text, predicted_label) VALUES ('B02', '🔥', 'No');
INSERT INTO comments_tagged (post_id, comment_text, predicted_label) VALUES ('B02', '❤️', 'No');
INSERT INTO comments_tagged (post_id, comment_text, predicted_label) VALUES ('B02', '❤️🔥', 'No');
INSERT INTO comments_tagged (post_id, comment_text, predicted_label) VALUES ('B02', 'Lovely Couple ❤️😍', 'Yes');
INSERT INTO comments_tagged (post_id, comment_text, predicted_label) VALUES ('B02', '🔥🔥', 'No');
INSERT INTO comments_tagged (post_id, comment_text, predicted_label) VALUES ('B03', '👏👏👏👏👏👏', 'No');
INSERT INTO comments_tagged (post_id, comment_text, predicted_label) VALUES ('B03', '👏👏👏', 'No');
INSERT INTO comments_tagged (post_id, comment_text, predicted_label) VALUES ('B03', '💜💜', 'No');
INSERT INTO comments_tagged (post_id, comment_text, predicted_label) VALUES ('B03', '😍', 'No');
INSERT INTO comments_tagged (post_id, comment_text, predicted_label) VALUES ('B03', 'हरी हरे कृष्ण बाबा', 'Yes');
INSERT INTO comments_tagged (post_id, comment_text, predicted_label) VALUES ('B03', '❤️❤️❤️❤️', 'No');
INSERT INTO comments_tagged (post_id, comment_text, predicted_label) VALUES ('B03', '👏👏', 'No');
INSERT INTO comments_tagged (post_id, comment_text, predicted_label) VALUES ('B03', '😍❤️', 'No');
INSERT INTO comments_tagged (post_id, comment_text, predicted_label) VALUES ('B03', '❤️❤️', 'No');
INSERT INTO comments_tagged (post_id, comment_text, predicted_label) VALUES ('B03', '👏👏', 'No');
INSERT INTO comments_tagged (post_id, comment_text, predicted_label) VALUES ('B03', '👏❤️👏', 'No');
INSERT INTO comments_tagged (post_id, comment_text, predicted_label) VALUES ('B03', 'हरी हरे कृष्ण बाबा 🙌', 'Yes');
INSERT INTO comments_tagged (post_id, comment_text, predicted_label) VALUES ('B03', '🔥🔥', 'No');
INSERT INTO comments_tagged (post_id, comment_text, predicted_label) VALUES ('B03', '❤️❤️👏👏', 'No');
INSERT INTO comments_tagged (post_id, comment_text, predicted_label) VALUES ('B03', '👏👏', 'No');
INSERT INTO comments_tagged (post_id, comment_text, predicted_label) VALUES ('B03', '❤️❤️😍❤️❤️', 'No');
INSERT INTO comments_tagged (post_id, comment_text, predicted_label) VALUES ('B03', '❤️', 'No');
INSERT INTO comments_tagged (post_id, comment_text, predicted_label) VALUES ('B03', 'शिध्देश', 'No');
INSERT INTO comments_tagged (post_id, comment_text, predicted_label) VALUES ('B04', '🔥', 'No');
INSERT INTO comments_tagged (post_id, comment_text, predicted_label) VALUES ('B04', '🔥❤️', 'No');
INSERT INTO comments_tagged (post_id, comment_text, predicted_label) VALUES ('B04', '😍', 'No');
INSERT INTO comments_tagged (post_id, comment_text, predicted_label) VALUES ('B04', '❤️🔥', 'No');
INSERT INTO comments_tagged (post_id, comment_text, predicted_label) VALUES ('B04', 'Collab me', 'Yes');
INSERT INTO comments_tagged (post_id, comment_text, predicted_label) VALUES ('B04', 'Filter name❤️', 'Yes');
INSERT INTO comments_tagged (post_id, comment_text, predicted_label) VALUES ('B04', 'Navri baii ❤️🔥', 'Yes');
INSERT INTO comments_tagged (post_id, comment_text, predicted_label) VALUES ('B04', 'Bhau song name kay aahesss', 'Yes');
INSERT INTO comments_tagged (post_id, comment_text, predicted_label) VALUES ('B05', '❤️', 'No');
INSERT INTO comments_tagged (post_id, comment_text, predicted_label) VALUES ('B05', 'Radhe Radhe 🥰🥰', 'No');
INSERT INTO comments_tagged (post_id, comment_text, predicted_label) VALUES ('B05', '🔥', 'No');
INSERT INTO comments_tagged (post_id, comment_text, predicted_label) VALUES ('B05', '🙏🙏🚩🚩', 'No');
INSERT INTO comments_tagged (post_id, comment_text, predicted_label) VALUES ('B05', '🙏🙏🚩🚩', 'No');
INSERT INTO comments_tagged (post_id, comment_text, predicted_label) VALUES ('B05', 'Jay shree shyam', 'No');
INSERT INTO comments_tagged (post_id, comment_text, predicted_label) VALUES ('B05', '❤️', 'No');
INSERT INTO comments_tagged (post_id, comment_text, predicted_label) VALUES ('B05', 'JAI SHREE SHYAM JII 👏🙌', 'No');
INSERT INTO comments_tagged (post_id, comment_text, predicted_label) VALUES ('B05', '😍😍😍', 'No');
INSERT INTO comments_tagged (post_id, comment_text, predicted_label) VALUES ('B05', '❤️❤️❤️❤️', 'No');
INSERT INTO comments_tagged (post_id, comment_text, predicted_label) VALUES ('B05', '❤️😍😍😍😍', 'No');
INSERT INTO comments_tagged (post_id, comment_text, predicted_label) VALUES ('B05', '😍❤️', 'No');
INSERT INTO comments_tagged (post_id, comment_text, predicted_label) VALUES ('B05', '❤️😍', 'No');
INSERT INTO comments_tagged (post_id, comment_text, predicted_label) VALUES ('B05', '🔥🔥❤️❤️', 'No');
INSERT INTO comments_tagged (post_id, comment_text, predicted_label) VALUES ('B05', '❤️❤️😍😍', 'No');
INSERT INTO comments_tagged (post_id, comment_text, predicted_label) VALUES ('B05', '🔥👏', 'No');
INSERT INTO comments_tagged (post_id, comment_text, predicted_label) VALUES ('B05', '❤️❤️', 'No');
INSERT INTO comments_tagged (post_id, comment_text, predicted_label) VALUES ('B05', '🙌❤️❤️', 'No');
INSERT INTO comments_tagged (post_id, comment_text, predicted_label) VALUES ('B06', '❤️', 'No');
INSERT INTO comments_tagged (post_id, comment_text, predicted_label) VALUES ('B06', '❤️', 'No');
INSERT INTO comments_tagged (post_id, comment_text, predicted_label) VALUES ('B06', 'कदाचित देवाने मला पण एक बहीण दिली असती...🥹💔😔', 'Yes');
INSERT INTO comments_tagged (post_id, comment_text, predicted_label) VALUES ('B06', 'एका मुलीच्या आयुष्यातला सर्वात कठीण क्षण 🥹❤️', 'Yes');
INSERT INTO comments_tagged (post_id, comment_text, predicted_label) VALUES ('B06', '❤️❤️❤️❤️❤️', 'No');
INSERT INTO comments_tagged (post_id, comment_text, predicted_label) VALUES ('B06', '❤️😍', 'No');
INSERT INTO comments_tagged (post_id, comment_text, predicted_label) VALUES ('B06', '😢😢😢😢', 'No');
INSERT INTO comments_tagged (post_id, comment_text, predicted_label) VALUES ('B06', '😢😢', 'No');
INSERT INTO comments_tagged (post_id, comment_text, predicted_label) VALUES ('B07', '😂😂😂', 'No');
INSERT INTO comments_tagged (post_id, comment_text, predicted_label) VALUES ('B07', '😂....आजी ऊटलीना मंग कळलं तुम्हाला...😂', 'Yes');
INSERT INTO comments_tagged (post_id, comment_text, predicted_label) VALUES ('B07', '😂😂😂😂', 'No');
INSERT INTO comments_tagged (post_id, comment_text, predicted_label) VALUES ('B07', '😂🔥🙌❤️', 'No');
INSERT INTO comments_tagged (post_id, comment_text, predicted_label) VALUES ('B07', 'बिच्चार लेकरु जेवन करता करता पळुन गेल.....😂😂', 'Yes');
INSERT INTO comments_tagged (post_id, comment_text, predicted_label) VALUES ('B07', '😂😂😂', 'No');
INSERT INTO comments_tagged (post_id, comment_text, predicted_label) VALUES ('B07', '😂😂', 'No');
INSERT INTO comments_tagged (post_id, comment_text, predicted_label) VALUES ('B07', '😂🔥🙌', 'No');
INSERT INTO comments_tagged (post_id, comment_text, predicted_label) VALUES ('B07', 'Konach lagnch yet nahi 😂😅', 'No');
INSERT INTO comments_tagged (post_id, comment_text, predicted_label) VALUES ('B08', '😍🔥', 'No');
INSERT INTO comments_tagged (post_id, comment_text, predicted_label) VALUES ('B08', '🔥🔥🔥', 'No');
INSERT INTO comments_tagged (post_id, comment_text, predicted_label) VALUES ('B08', '🔥', 'No');
INSERT INTO comments_tagged (post_id, comment_text, predicted_label) VALUES ('B08', '🔥🔥🔥', 'No');
INSERT INTO comments_tagged (post_id, comment_text, predicted_label) VALUES ('B08', '🔥🔥❤️', 'No');
INSERT INTO comments_tagged (post_id, comment_text, predicted_label) VALUES ('B08', 'Congrats bhau', 'Yes');
INSERT INTO comments_tagged (post_id, comment_text, predicted_label) VALUES ('B08', '❤️❤️❤️', 'No');
INSERT INTO comments_tagged (post_id, comment_text, predicted_label) VALUES ('B09', '❤️', 'No');
INSERT INTO comments_tagged (post_id, comment_text, predicted_label) VALUES ('B09', '।।', 'No');
INSERT INTO comments_tagged (post_id, comment_text, predicted_label) VALUES ('B09', '😂😂', 'No');
INSERT INTO comments_tagged (post_id, comment_text, predicted_label) VALUES ('B09', '💛😄', 'No');
INSERT INTO comments_tagged (post_id, comment_text, predicted_label) VALUES ('B09', '😂😂', 'No');
INSERT INTO comments_tagged (post_id, comment_text, predicted_label) VALUES ('B09', '😂😂🔥', 'No');
INSERT INTO comments_tagged (post_id, comment_text, predicted_label) VALUES ('B09', '❤️❤️', 'No');
INSERT INTO comments_tagged (post_id, comment_text, predicted_label) VALUES ('B09', 'c t. 🔥🔥🙌', 'No');
INSERT INTO comments_tagged (post_id, comment_text, predicted_label) VALUES ('B09', 'Ni', 'No');
INSERT INTO comments_tagged (post_id, comment_text, predicted_label) VALUES ('B09', '😂😂😂😂😂😂😂😂😂🔥🔥🔥🔥', 'No');
INSERT INTO comments_tagged (post_id, comment_text, predicted_label) VALUES ('B09', 'आमचा आयुष्यातून delet झालेला सण 😂', 'Yes');
INSERT INTO comments_tagged (post_id, comment_text, predicted_label) VALUES ('B09', 'श', 'No');
INSERT INTO comments_tagged (post_id, comment_text, predicted_label) VALUES ('B09', '😂धझ', 'No');
INSERT INTO comments_tagged (post_id, comment_text, predicted_label) VALUES ('B09', '🔥🔥', 'No');
INSERT INTO comments_tagged (post_id, comment_text, predicted_label) VALUES ('B09', '🔥', 'No');
INSERT INTO comments_tagged (post_id, comment_text, predicted_label) VALUES ('B09', 'Cm nfl', 'No');
INSERT INTO comments_tagged (post_id, comment_text, predicted_label) VALUES ('B09', '❤️❤️😍😍', 'No');
INSERT INTO comments_tagged (post_id, comment_text, predicted_label) VALUES ('B09', '🔥🔥🔥', 'No');
INSERT INTO comments_tagged (post_id, comment_text, predicted_label) VALUES ('B09', '❤️', 'No');
INSERT INTO comments_tagged (post_id, comment_text, predicted_label) VALUES ('B09', '🧿💗😊', 'No');
INSERT INTO comments_tagged (post_id, comment_text, predicted_label) VALUES ('B09', '🙌❤️', 'No');
INSERT INTO comments_tagged (post_id, comment_text, predicted_label) VALUES ('B09', '🔥', 'No');
INSERT INTO comments_tagged (post_id, comment_text, predicted_label) VALUES ('B09', '💗', 'No');
INSERT INTO comments_tagged (post_id, comment_text, predicted_label) VALUES ('B09', '😂😂', 'No');
INSERT INTO comments_tagged (post_id, comment_text, predicted_label) VALUES ('B09', '😂', 'No');
INSERT INTO comments_tagged (post_id, comment_text, predicted_label) VALUES ('B09', 'Starting 🔥🔥🔥 jalwa hai bhai 😂😂', 'Yes');
INSERT INTO comments_tagged (post_id, comment_text, predicted_label) VALUES ('B09', '😍😍😍', 'No');
INSERT INTO comments_tagged (post_id, comment_text, predicted_label) VALUES ('B09', '🔥', 'No');
INSERT INTO comments_tagged (post_id, comment_text, predicted_label) VALUES ('B09', '👏👏👏', 'No');
INSERT INTO comments_tagged (post_id, comment_text, predicted_label) VALUES ('B09', '❤️', 'No');
INSERT INTO comments_tagged (post_id, comment_text, predicted_label) VALUES ('B09', '❤️🙌', 'No');
INSERT INTO comments_tagged (post_id, comment_text, predicted_label) VALUES ('B09', '❤️❤️❤️❤️❤️', 'No');
INSERT INTO comments_tagged (post_id, comment_text, predicted_label) VALUES ('B09', '😂😂😂😂', 'No');
INSERT INTO comments_tagged (post_id, comment_text, predicted_label) VALUES ('B09', '😂😂😂😂', 'No');
INSERT INTO comments_tagged (post_id, comment_text, predicted_label) VALUES ('B09', '😍', 'No');
INSERT INTO comments_tagged (post_id, comment_text, predicted_label) VALUES ('B09', '😍😍', 'No');
INSERT INTO comments_tagged (post_id, comment_text, predicted_label) VALUES ('B09', '😍', 'No');
INSERT INTO comments_tagged (post_id, comment_text, predicted_label) VALUES ('B09', '😍😍😍', 'No');
INSERT INTO comments_tagged (post_id, comment_text, predicted_label) VALUES ('B09', '😍😍', 'No');
INSERT INTO comments_tagged (post_id, comment_text, predicted_label) VALUES ('B09', '😘🥰', 'No');
INSERT INTO comments_tagged (post_id, comment_text, predicted_label) VALUES ('B10', 'classy shoot and editing...', 'No');
INSERT INTO comments_tagged (post_id, comment_text, predicted_label) VALUES ('B10', 'Quality shoot', 'No');
INSERT INTO comments_tagged (post_id, comment_text, predicted_label) VALUES ('B10', 'Very smart', 'No');
INSERT INTO comments_tagged (post_id, comment_text, predicted_label) VALUES ('B10', 'Beautiful', 'No');
INSERT INTO comments_tagged (post_id, comment_text, predicted_label) VALUES ('B10', 'Cute', 'No');
INSERT INTO comments_tagged (post_id, comment_text, predicted_label) VALUES ('B10', 'Kup mast', 'No');
INSERT INTO comments_tagged (post_id, comment_text, predicted_label) VALUES ('B10', 'Kashi god ahes', 'No');
INSERT INTO comments_tagged (post_id, comment_text, predicted_label) VALUES ('B10', 'Najar n lagu...', 'Yes');
INSERT INTO comments_tagged (post_id, comment_text, predicted_label) VALUES ('B10', 'Mi swargatch aalo ki kay...', 'Yes');
INSERT INTO comments_tagged (post_id, comment_text, predicted_label) VALUES ('B11', '❤️', 'No');
INSERT INTO comments_tagged (post_id, comment_text, predicted_label) VALUES ('B11', '❤️', 'No');
INSERT INTO comments_tagged (post_id, comment_text, predicted_label) VALUES ('B11', '😮😮', 'No');
INSERT INTO comments_tagged (post_id, comment_text, predicted_label) VALUES ('B11', '❤️🔥🔥😍🙌', 'No');
INSERT INTO comments_tagged (post_id, comment_text, predicted_label) VALUES ('B11', '🔥🔥', 'No');
INSERT INTO comments_tagged (post_id, comment_text, predicted_label) VALUES ('B11', '#_mali pura 🔥🙌', 'No');
INSERT INTO comments_tagged (post_id, comment_text, predicted_label) VALUES ('B11', '🔥🔥🔥', 'No');
INSERT INTO comments_tagged (post_id, comment_text, predicted_label) VALUES ('B11', '😍😍🔥', 'No');
INSERT INTO comments_tagged (post_id, comment_text, predicted_label) VALUES ('B11', '😍😍', 'No');
INSERT INTO comments_tagged (post_id, comment_text, predicted_label) VALUES ('B11', '🔥🔥🔥', 'No');
INSERT INTO comments_tagged (post_id, comment_text, predicted_label) VALUES ('B12', 'Collab', 'Yes');
INSERT INTO comments_tagged (post_id, comment_text, predicted_label) VALUES ('B12', '🔥', 'No');
INSERT INTO comments_tagged (post_id, comment_text, predicted_label) VALUES ('B12', 'आई माऊली 🙏🥰', 'Yes');
INSERT INTO comments_tagged (post_id, comment_text, predicted_label) VALUES ('B12', '❤️❤️', 'No');
INSERT INTO comments_tagged (post_id, comment_text, predicted_label) VALUES ('B12', '🙌', 'No');
INSERT INTO comments_tagged (post_id, comment_text, predicted_label) VALUES ('B12', 'Aaisaheb🙏❤️', 'Yes');
INSERT INTO comments_tagged (post_id, comment_text, predicted_label) VALUES ('B12', 'आईसाहेब 🌸🙌', 'Yes');
INSERT INTO comments_tagged (post_id, comment_text, predicted_label) VALUES ('B12', 'कुलस्वामिनी🚩🙏', 'Yes');
INSERT INTO comments_tagged (post_id, comment_text, predicted_label) VALUES ('B12', 'भगवती 🙌🔱🚩', 'No');
INSERT INTO comments_tagged (post_id, comment_text, predicted_label) VALUES ('B12', '🙌🚩', 'No');
INSERT INTO comments_tagged (post_id, comment_text, predicted_label) VALUES ('B12', '🔥🔥', 'No');
INSERT INTO comments_tagged (post_id, comment_text, predicted_label) VALUES ('B12', 'आईसाहेब ❤️🙏', 'Yes');
INSERT INTO comments_tagged (post_id, comment_text, predicted_label) VALUES ('B12', '🙌❤️', 'No');
INSERT INTO comments_tagged (post_id, comment_text, predicted_label) VALUES ('B12', 'कुलस्वामिनी 🚩🙏', 'Yes');
INSERT INTO comments_tagged (post_id, comment_text, predicted_label) VALUES ('B12', '🙌❤️', 'No');
INSERT INTO comments_tagged (post_id, comment_text, predicted_label) VALUES ('B12', '👏👏👏', 'No');
INSERT INTO comments_tagged (post_id, comment_text, predicted_label) VALUES ('B12', 'आई जगदंब 💕💕', 'Yes');
INSERT INTO comments_tagged (post_id, comment_text, predicted_label) VALUES ('B12', 'आईसाहेब ❤️❤️🙏🙏', 'Yes');
INSERT INTO comments_tagged (post_id, comment_text, predicted_label) VALUES ('B12', '🔥🔥🔥', 'No');
INSERT INTO comments_tagged (post_id, comment_text, predicted_label) VALUES ('B12', '❤️', 'No');
INSERT INTO comments_tagged (post_id, comment_text, predicted_label) VALUES ('B12', 'Jai mata di', 'No');
INSERT INTO comments_tagged (post_id, comment_text, predicted_label) VALUES ('B12', 'Jai mata di', 'No');
INSERT INTO comments_tagged (post_id, comment_text, predicted_label) VALUES ('B12', '❤️❤️', 'No');
INSERT INTO comments_tagged (post_id, comment_text, predicted_label) VALUES ('B12', '🙌🙌', 'No');
INSERT INTO comments_tagged (post_id, comment_text, predicted_label) VALUES ('B12', 'Aai❤️', 'Yes');
INSERT INTO comments_tagged (post_id, comment_text, predicted_label) VALUES ('B12', 'Aai 🙏', 'Yes');
INSERT INTO comments_tagged (post_id, comment_text, predicted_label) VALUES ('B12', 'Maa 🙌', 'No');
INSERT INTO comments_tagged (post_id, comment_text, predicted_label) VALUES ('B12', '❤️❤️', 'No');
INSERT INTO comments_tagged (post_id, comment_text, predicted_label) VALUES ('B12', 'रेणुका माता की जय ❤️🙌', 'Yes');
INSERT INTO comments_tagged (post_id, comment_text, predicted_label) VALUES ('B12', 'श्री रेणुका माते की जय', 'Yes');
INSERT INTO comments_tagged (post_id, comment_text, predicted_label) VALUES ('B12', 'Ma', 'No');
INSERT INTO comments_tagged (post_id, comment_text, predicted_label) VALUES ('B12', 'Aai Shree Ranuka Mauli 🚩🚩🚩', 'Yes');
INSERT INTO comments_tagged (post_id, comment_text, predicted_label) VALUES ('B12', 'Real Motivation 💀🚩', 'No');
INSERT INTO comments_tagged (post_id, comment_text, predicted_label) VALUES ('B12', 'एक नंबर भावा जय अंबे ❤️', 'No');
INSERT INTO comments_tagged (post_id, comment_text, predicted_label) VALUES ('B12', '❤️🙌', 'No');
INSERT INTO comments_tagged (post_id, comment_text, predicted_label) VALUES ('B12', 'आई माऊली 🙏', 'Yes');
INSERT INTO comments_tagged (post_id, comment_text, predicted_label) VALUES ('B12', 'आई रेणुका माते की जय ❤️🙏', 'Yes');
INSERT INTO comments_tagged (post_id, comment_text, predicted_label) VALUES ('B12', 'आई ❤️🙌', 'Yes');
INSERT INTO comments_tagged (post_id, comment_text, predicted_label) VALUES ('B12', 'Jagdamba 🙏', 'No');
INSERT INTO comments_tagged (post_id, comment_text, predicted_label) VALUES ('B12', 'Kuldaivat 🙏🌺', 'No');
INSERT INTO comments_tagged (post_id, comment_text, predicted_label) VALUES ('B12', '🌸', 'No');
INSERT INTO comments_tagged (post_id, comment_text, predicted_label) VALUES ('B12', '👏👏👏', 'No');
INSERT INTO comments_tagged (post_id, comment_text, predicted_label) VALUES ('B12', 'Aai Renuka Mata ki jay', 'Yes');
INSERT INTO comments_tagged (post_id, comment_text, predicted_label) VALUES ('B12', '❤️❤️❤️❤️', 'No');
INSERT INTO comments_tagged (post_id, comment_text, predicted_label) VALUES ('B12', '😍❤️', 'No');
INSERT INTO comments_tagged (post_id, comment_text, predicted_label) VALUES ('B12', '❤️🙌', 'No');
INSERT INTO comments_tagged (post_id, comment_text, predicted_label) VALUES ('B12', '👏👏', 'No');
INSERT INTO comments_tagged (post_id, comment_text, predicted_label) VALUES ('B12', '🙌❤️', 'No');
INSERT INTO comments_tagged (post_id, comment_text, predicted_label) VALUES ('B12', '😍😍😍', 'No');

-- Query 1: Topic-wise Average Views and Shares (creator_B Reels)
SELECT topic, COUNT(*) AS reels, ROUND(AVG(views)) AS avg_views, ROUND(AVG(shares)) AS avg_shares FROM posts WHERE creator = 'creator_B' GROUP BY topic ORDER BY avg_views DESC;

-- Query 2: Relatability Summary by Post ID
SELECT post_id, COUNT(*) AS total_comments, SUM(CASE WHEN predicted_label = 'Yes' THEN 1 ELSE 0 END) AS relatable_count FROM comments_tagged GROUP BY post_id ORDER BY total_comments DESC;

-- Query 3: Join Posts & Comments for Engagement View
SELECT p.post_id, p.topic, p.views, p.shares, p.saves, COUNT(c.id) AS mapped_comments FROM posts p LEFT JOIN comments_tagged c ON p.post_id = c.post_id WHERE p.creator = 'creator_B' GROUP BY p.post_id, p.topic, p.views, p.shares, p.saves ORDER BY p.views DESC;