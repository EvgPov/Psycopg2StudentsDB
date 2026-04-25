class Student:
    def __init__(self, name, email, score=0, id=None, created_at=None, extra_info=None, file_data=None):
        self.id = id
        self._name = name
        self._email = email
        self._score = score
        self.created_at = created_at
        self.extra_info = extra_info
        self.file_data = file_data

    @property
    def name(self):
        return self._name

    @property
    def email(self):
        return self._email

    @property
    def score(self):
        return self._score

    def __str__(self):
        fields = {
            "ID": self.id,
            "Name": self.name,
            "Email": self.email,
            "Score": self.score,
            "Created at": self.created_at,
            "Extra info": self.extra_info,
            "File data": f"{len(self.file_data)} bytes" if self.file_data else None,
        }

        return "\n".join(
            f"{key}: {value}"
            for key, value in fields.items()
            if value is not None
        )

