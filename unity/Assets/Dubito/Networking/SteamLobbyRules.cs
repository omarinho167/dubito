using System.Globalization;
using System.Text;
using Dubito.Protocol;

namespace Dubito.Networking
{
    // Pure boundary validation, shared with dotnet tests. No Steam/Unity types.
    public static class SteamLobbyRules
    {
        public const string GameKey = "dubito";
        public const string GameValue = "1";
        public const string ProtocolKey = "dubito_protocol";
        public const string HostKey = "dubito_host";
        public const string SteamUnavailable = "Steam n’est pas lancé. Ouvre Steam, puis réessaie.";
        public const string VersionMismatch = "Les versions de Dubito sont différentes. Vérifiez tous les deux les mises à jour dans Steam, puis réessaie.";
        public const string LobbyFull = "Le salon est plein. Demande une nouvelle invitation quand une place se libère.";
        public const string AlreadyStarted = "La partie a déjà commencé. Demande à tes amis de t’inviter après la partie.";
        public const string LobbyClosed = "Le salon a été fermé. Demande un nouveau code à l’hôte.";
        public const string UnknownLobby = "Ce code ne correspond à aucun salon ouvert. Vérifie le code reçu.";
        public const string CodeDigitsOnly = "Le code du salon contient uniquement des chiffres. Vérifie le code reçu.";
        public const string ConnectionFailed = "Connexion à Steam indisponible. Vérifie que Steam est en ligne, puis réessaie.";

        public static bool TryParseLobbyCode(string code, out ulong lobbyId) =>
            ulong.TryParse(code?.Trim(), NumberStyles.None, CultureInfo.InvariantCulture, out lobbyId) && lobbyId != 0;

        public static bool TryParseConnectLobby(string[] arguments, out ulong lobbyId)
        {
            lobbyId = 0;
            if (arguments == null) return false;
            for (int i = 0; i < arguments.Length; i++)
                if (arguments[i] == "+connect_lobby")
                    return i + 1 < arguments.Length && TryParseLobbyCode(arguments[i + 1], out lobbyId);
            return false;
        }

        // null means valid. Check the game marker before the version on shared App ID 480.
        public static string ValidateLobbyData(string game, string protocol, string host, out ulong hostId)
        {
            hostId = 0;
            if (game != GameValue) return "Ce salon n'est pas une partie Dubito";
            if (protocol != ProtocolInfo.Version.ToString(CultureInfo.InvariantCulture))
                return VersionMismatch;
            if (!TryParseLobbyCode(host, out hostId)) return ConnectionFailed;
            return null;
        }

        // Protocol counts UTF-16 characters. Never split a surrogate pair at its limit,
        // and replace malformed UTF-16 so the strict protocol UTF-8 encoder can accept it.
        public static string TruncatePlayerName(string name)
        {
            if (string.IsNullOrEmpty(name)) return "";
            var result = new StringBuilder();
            for (int i = 0; i < name.Length && result.Length < ProtocolInfo.MaxPlayerNameCharacters; i++)
            {
                char ch = name[i];
                if (char.IsHighSurrogate(ch) && i + 1 < name.Length && char.IsLowSurrogate(name[i + 1]))
                {
                    if (result.Length + 2 > ProtocolInfo.MaxPlayerNameCharacters) break;
                    result.Append(ch).Append(name[++i]);
                }
                else result.Append(char.IsSurrogate(ch) ? '\uFFFD' : ch);
            }
            return result.ToString();
        }
    }
}
