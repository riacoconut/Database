BEGIN;

CREATE TABLE IF NOT EXISTS public.customer
(
    customer_id integer NOT NULL,
    first_name character varying(50) NOT NULL,
    last_name character varying(50) NOT NULL,
    phone character varying(15) NOT NULL,
    email character varying(100) NOT NULL,
    CONSTRAINT customer_pkey PRIMARY KEY (customer_id),
    CONSTRAINT customer_email_unique UNIQUE (email)
);

CREATE TABLE IF NOT EXISTS public.courier
(
    courier_id integer NOT NULL,
    first_name character varying(50) NOT NULL,
    last_name character varying(50) NOT NULL,
    phone character varying(15) NOT NULL,
    vehicle_type character varying(30) NOT NULL,
    CONSTRAINT courier_pkey PRIMARY KEY (courier_id)
);

CREATE TABLE IF NOT EXISTS public.package
(
    package_id integer NOT NULL,
    sender_id integer NOT NULL,
    receiver_id integer NOT NULL,
    weight integer NOT NULL,
    dimensions character varying(50) NOT NULL,
    description character varying(255),
    cost integer NOT NULL,
    CONSTRAINT package_pkey PRIMARY KEY (package_id),
    CONSTRAINT package_weight_check CHECK (weight > 0),
    CONSTRAINT package_cost_check CHECK (cost > 0)
);

CREATE TABLE IF NOT EXISTS public.delivery
(
    delivery_id integer NOT NULL,
    package_id integer NOT NULL,
    courier_id integer NOT NULL,
    pickup_address character varying(255) NOT NULL,
    delivery_address character varying(255) NOT NULL,
    pickup_date timestamp with time zone NOT NULL,
    delivery_date timestamp with time zone,
    status character varying(20) NOT NULL DEFAULT 'pending',
    CONSTRAINT delivery_pkey PRIMARY KEY (delivery_id)
);

ALTER TABLE IF EXISTS public.package
    ADD CONSTRAINT package_sender_fk FOREIGN KEY (sender_id)
    REFERENCES public.customer (customer_id) MATCH SIMPLE
    ON UPDATE NO ACTION
    ON DELETE NO ACTION;

ALTER TABLE IF EXISTS public.package
    ADD CONSTRAINT package_receiver_fk FOREIGN KEY (receiver_id)
    REFERENCES public.customer (customer_id) MATCH SIMPLE
    ON UPDATE NO ACTION
    ON DELETE NO ACTION;

ALTER TABLE IF EXISTS public.delivery
    ADD CONSTRAINT delivery_package_fk FOREIGN KEY (package_id)
    REFERENCES public.package (package_id) MATCH SIMPLE
    ON UPDATE NO ACTION
    ON DELETE NO ACTION;

ALTER TABLE IF EXISTS public.delivery
    ADD CONSTRAINT delivery_courier_fk FOREIGN KEY (courier_id)
    REFERENCES public.courier (courier_id) MATCH SIMPLE
    ON UPDATE NO ACTION
    ON DELETE NO ACTION;

END;