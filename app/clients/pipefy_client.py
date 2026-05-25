class PipefyClient:
    """
    Cliente responsável pelas mutations GraphQL do Pipefy.
    """

    @staticmethod
    def build_create_card_mutation(
        name: str,
        email: str,
        assets_value: float,
    ) -> str:
        """
        Monta mutation de criação de card.

        Args:
            name: Nome do cliente.
            email: Email do cliente.
            assets_value: Patrimônio do cliente.

        Returns:
            str: Mutation GraphQL.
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
        Monta mutation de atualização do card.

        Args:
            card_id: ID do card.
            status: Novo status.
            priority: Prioridade calculada.

        Returns:
            str: Mutation GraphQL.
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
