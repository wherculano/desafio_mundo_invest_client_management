class PipefyClient:
    """
    Client responsible for Pipefy's GraphQL mutations.
    """

    @staticmethod
    def build_create_card_mutation(
        name: str,
        email: str,
        assets_value: float,
    ) -> str:
        """
        Sets up a card creation mutation.

        Args:
            name: Client name.
            email: Client email.
            assets_value: Client's assets.

        Returns:
            str: GraphQL mutation.
        """
        return f"""
        mutation {{
          createCard(
            input: {{
              title: "{name}"
            }}
          ) {{
            card {{
              id
            }}
          }}
        }}
        """

    @staticmethod
    def build_update_card_mutation(
        card_id: str,
        status: str,
        priority: str,
    ) -> str:
        """
        Sets up card update mutation.

        Args:
            card_id: Card ID.
            status: New status.
            priority: Calculated priority.

        Returns:
            str: GraphQL Mutation
        """
        return f"""
        mutation {{
          updateCardField(
            input: {{
              card_id: "{card_id}",
              value: "{status}"
            }}
          ) {{
            success
          }}
        }}
        """
