-- Bankacılık analizi: star schema
CREATE SCHEMA banka;

-- Boyut tabloları
CREATE TABLE banka.banka_grubu (
    grup_kod   INT PRIMARY KEY,
    grup_adi   TEXT
);

CREATE TABLE banka.para_birimi (
    pb_kod     TEXT PRIMARY KEY,
    pb_adi     TEXT
);

CREATE TABLE banka.vade (
    vade_kod   TEXT PRIMARY KEY,
    vade_adi   TEXT
);

CREATE TABLE banka.tarih (
    tarih      DATE PRIMARY KEY,
    yil        INT,
    ay         INT
);

CREATE TABLE banka.kalem (
    kalem_id     INT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    kaynak       TEXT,
    kalem_adi    TEXT,
    alt_toplam   BOOLEAN,
    standart_ad  TEXT,
    UNIQUE ( kaynak, kalem_adi )
);

-- Fact tabloları
CREATE TABLE banka.kredi (
    tarih      DATE    REFERENCES banka.tarih ( tarih ),
    grup_kod   INT     REFERENCES banka.banka_grubu ( grup_kod ),
    kalem_id   INT     REFERENCES banka.kalem ( kalem_id ),
    pb_kod     TEXT    REFERENCES banka.para_birimi ( pb_kod ),
    vade_kod   TEXT    REFERENCES banka.vade ( vade_kod ),
    deger      NUMERIC,
    PRIMARY KEY ( tarih, grup_kod, kalem_id, pb_kod, vade_kod )
);

CREATE TABLE banka.rasyo (
    tarih      DATE    REFERENCES banka.tarih ( tarih ),
    grup_kod   INT     REFERENCES banka.banka_grubu ( grup_kod ),
    kalem_id   INT     REFERENCES banka.kalem ( kalem_id ),
    deger      NUMERIC,
    PRIMARY KEY ( tarih, grup_kod, kalem_id )
);

-- Sabit satırlar
INSERT INTO banka.vade ( vade_kod, vade_adi )
VALUES ( 'KISA', 'Kısa vadeli' ),
       ( 'ORTA_UZUN', 'Orta ve uzun vadeli' ),
       ( 'TOPLAM', 'Toplam' );

INSERT INTO banka.para_birimi ( pb_kod, pb_adi )
VALUES ( 'TL', 'Türk lirası' ),
       ( 'YP', 'Yabancı para' ),
       ( 'TOPLAM', 'Toplam' );