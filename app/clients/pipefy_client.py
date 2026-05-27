class PipefyClient:
    """
    Client responsible for Pipefy's GraphQL mutations.
    """

    PIPE_ID = 123456

    @staticmethod
    def build_create_card_mutation(
        name: str,
        email: str,
        assets_value: float,
    ) -> dict:
        """
        Sets up a card creation mutation.

        Args:
            name: Client name.
            email: Client email.
            assets_value: Client's assets.

        Returns:
            dict: Payload GraphQL.
        """
        return {
            "query": """
                mutation CreateCard(
                    $input: CreateCardInput!
                ) {
                    createCard(input: $input) {
                        card {
                            id
                            title
                        }
                    }
                }
            """,
            "variables": {
                "input": {
                    "pipe_id": PipefyClient.PIPE_ID,
                    "title": name,
                    "fields_attributes": [
                        {
                            "field_id": "email",
                            "field_value": email,
                        },
                        {
                            "field_id": "valor_patrimonio",
                            "field_value": str(assets_value),
                        },
                    ],
                },
            },
        }

    @staticmethod
    def build_update_card_mutation(
        card_id: str,
        field_id: str,
        value: str,
    ) -> dict:
        """
        Sets up card update mutation.

        Args:
            card_id: Card ID.
            status: New status.
            priority: Calculated priority.

        Returns:
            dict: Payload GraphQL.
        """
        return {
            "query": """
                mutation UpdateCardField(
                    $input: UpdateCardFieldInput!
                ) {
                    updateCardField(input: $input) {
                        success
                    }
                }
            """,
            "variables": {
                "input": {
                    "card_id": card_id,
                    "field_id": field_id,
                    "new_value": value,
                },
            },
        }
