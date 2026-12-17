class Customer:
    """A customer account, loaded by the account store and passed to every flow of the order desk."""

    def __init__(self, customer_id, name, email, phone, street, postcode, city, country,
                 language, newsletter, loyalty_points, created_at):
        self.customer_id = customer_id
        self.name = name
        self.email = email
        self.phone = phone
        self.street = street
        self.postcode = postcode
        self.city = city
        self.country = country
        self.language = language
        self.newsletter = newsletter
        self.loyalty_points = loyalty_points
        self.created_at = created_at
