"""
Simple bilingual (English / French) translation system for CleanStreets.
Uses session['lang'] = 'en' | 'fr'
"""

TRANSLATIONS = {
    # Navigation & common
    'Events': {'en': 'Events', 'fr': 'Événements'},
    'Dashboard': {'en': 'Dashboard', 'fr': 'Tableau de bord'},
    'Create Event': {'en': 'Create Event', 'fr': 'Créer un événement'},
    'Login': {'en': 'Login', 'fr': 'Connexion'},
    'Register': {'en': 'Register', 'fr': "S'inscrire"},
    'Logout': {'en': 'Logout', 'fr': 'Déconnexion'},
    'Leaderboard': {'en': 'Leaderboard', 'fr': 'Classement'},
    'Home': {'en': 'Home', 'fr': 'Accueil'},
    'Language': {'en': 'Language', 'fr': 'Langue'},
    'Points': {'en': 'Points', 'fr': 'Points'},
    'pts': {'en': 'pts', 'fr': 'pts'},
    'All': {'en': 'All', 'fr': 'Tous'},
    'View': {'en': 'View', 'fr': 'Voir'},
    'Manage': {'en': 'Manage', 'fr': 'Gérer'},
    'Cancel': {'en': 'Cancel', 'fr': 'Annuler'},
    'You': {'en': 'You', 'fr': 'Vous'},
    'Actions': {'en': 'Actions', 'fr': 'Actions'},
    'Community Cleanup': {'en': 'Community Cleanup', 'fr': 'Nettoyage communautaire'},
    'Environment · ClimateTech': {'en': 'Environment · ClimateTech', 'fr': 'Environnement · ClimateTech'},

    # Roles
    'volunteer': {'en': 'Volunteer', 'fr': 'Bénévole'},
    'organiser': {'en': 'Organiser', 'fr': 'Organisateur'},
    'Volunteer': {'en': 'Volunteer', 'fr': 'Bénévole'},
    'Organiser': {'en': 'Organiser', 'fr': 'Organisateur'},

    # Event & Zone Statuses
    'upcoming': {'en': 'Upcoming', 'fr': 'À venir'},
    'Upcoming': {'en': 'Upcoming', 'fr': 'À venir'},
    'completed': {'en': 'Completed', 'fr': 'Terminé'},
    'Completed': {'en': 'Completed', 'fr': 'Terminés'},
    'ongoing': {'en': 'Ongoing', 'fr': 'En cours'},
    'Ongoing': {'en': 'Ongoing', 'fr': 'En cours'},
    'cancelled': {'en': 'Cancelled', 'fr': 'Annulé'},
    'Cancelled': {'en': 'Cancelled', 'fr': 'Annulé'},
    'pending': {'en': 'Pending', 'fr': 'En attente'},
    'Pending': {'en': 'Pending', 'fr': 'En attente'},
    'in_progress': {'en': 'In Progress', 'fr': 'En cours'},
    'In Progress': {'en': 'In Progress', 'fr': 'En cours'},
    'cleared': {'en': 'Cleared', 'fr': 'Nettoyée'},
    'Cleared': {'en': 'Cleared', 'fr': 'Nettoyée'},

    # Waste Types
    'General waste': {'en': 'General waste', 'fr': 'Déchets généraux'},
    'Plastic': {'en': 'Plastic', 'fr': 'Plastique'},
    'Organic / Green waste': {'en': 'Organic / Green waste', 'fr': 'Déchets organiques / verts'},
    'Electronic waste': {'en': 'Electronic waste', 'fr': 'Déchets électroniques'},
    'Mixed / Hazardous': {'en': 'Mixed / Hazardous', 'fr': 'Déchets mixtes / dangereux'},
    'Other': {'en': 'Other', 'fr': 'Autre'},

    # Home / Index
    'hero_title': {
        'en': 'Clean our streets, together.',
        'fr': 'Nettoyons nos rues, ensemble.'
    },
    'hero_subtitle': {
        'en': 'Organise community clean-ups, mobilise volunteers and track cleared zones.',
        'fr': 'Organisez des nettoyages communautaires, mobilisez des bénévoles et suivez les zones nettoyées.'
    },
    'Browse Events': {'en': 'Browse Events', 'fr': 'Voir les événements'},
    'Get Started': {'en': 'Get Started', 'fr': 'Commencer'},
    'Upcoming Clean-ups': {'en': 'Upcoming Clean-ups', 'fr': 'Prochains nettoyages'},
    'No upcoming events yet.': {
        'en': 'No upcoming events yet. Be the first to organise one!',
        'fr': 'Aucun événement à venir. Soyez le premier à en organiser un !'
    },
    'View all events': {'en': 'View all events', 'fr': 'Voir tous les événements'},
    'spots left': {'en': 'spots left', 'fr': 'places restantes'},
    'volunteers': {'en': 'volunteers', 'fr': 'bénévoles'},
    'Plan clean-ups with date, location, waste type and capacity.': {
        'en': 'Plan clean-ups with date, location, waste type and capacity.',
        'fr': 'Planifiez des nettoyages avec date, lieu, type de déchets et capacité.'
    },
    'Mobilise neighbours and track every sign-up in one place.': {
        'en': 'Mobilise neighbours and track every sign-up in one place.',
        'fr': 'Mobilisez vos voisins et suivez chaque inscription au même endroit.'
    },
    'Split the area into zones and mark progress as you clean.': {
        'en': 'Split the area into zones and mark progress as you clean.',
        'fr': 'Divisez la zone en secteurs et suivez les progrès au fil du nettoyage.'
    },
    'Earn points for real impact and climb the public ranking.': {
        'en': 'Earn points for real impact and climb the public ranking.',
        'fr': 'Gagnez des points pour votre impact réel et grimpez dans le classement.'
    },

    # Auth
    'Create your account': {'en': 'Create your account', 'fr': 'Créer votre compte'},
    'Already have an account?': {'en': 'Already have an account?', 'fr': 'Vous avez déjà un compte ?'},
    'Log in here': {'en': 'Log in here', 'fr': 'Connectez-vous ici'},
    'Welcome back': {'en': 'Welcome back', 'fr': 'Bon retour'},
    'Email': {'en': 'Email', 'fr': 'E-mail'},
    'Password': {'en': 'Password', 'fr': 'Mot de passe'},
    'Username': {'en': 'Username', 'fr': "Nom d'utilisateur"},
    'Confirm Password': {'en': 'Confirm Password', 'fr': 'Confirmer le mot de passe'},
    'I want to join as': {'en': 'I want to join as', 'fr': "Je souhaite m'inscrire en tant que"},
    "Don't have an account?": {'en': "Don't have an account?", 'fr': "Vous n'avez pas de compte ?"},
    'Register here': {'en': 'Register here', 'fr': 'Inscrivez-vous ici'},
    'Join the community clean-up movement': {
        'en': 'Join the community clean-up movement',
        'fr': 'Rejoignez le mouvement de nettoyage citoyen'
    },

    # Dashboard
    'My Events': {'en': 'My Events', 'fr': 'Mes événements'},
    'My Sign-ups': {'en': 'My Sign-ups', 'fr': 'Mes inscriptions'},
    'You have not created any events yet.': {
        'en': 'You have not created any events yet.',
        'fr': "Vous n'avez pas encore créé d'événement."
    },
    'You have not signed up for any events yet.': {
        'en': 'You have not signed up for any events yet.',
        'fr': "Vous n'êtes inscrit à aucun événement pour le moment."
    },
    'Create your first event': {'en': 'Create your first event', 'fr': 'Créer votre premier événement'},
    'Browse events': {'en': 'Browse events', 'fr': 'Parcourir les événements'},
    'Your points': {'en': 'Your points', 'fr': 'Vos points'},
    'See leaderboard': {'en': 'See leaderboard', 'fr': 'Voir le classement'},

    # Events list
    'All Events': {'en': 'All Events', 'fr': 'Tous les événements'},
    'No events found.': {'en': 'No events found.', 'fr': 'Aucun événement trouvé.'},
    'Filter': {'en': 'Filter', 'fr': 'Filtrer'},

    # Event detail
    'Location': {'en': 'Location', 'fr': 'Lieu'},
    'Date & Time': {'en': 'Date & Time', 'fr': 'Date et heure'},
    'Waste Type': {'en': 'Waste Type', 'fr': 'Type de déchets'},
    'Organiser': {'en': 'Organiser', 'fr': 'Organisateur'},
    'Status': {'en': 'Status', 'fr': 'Statut'},
    'Sign Up': {'en': 'Sign Up', 'fr': "S'inscrire"},
    'Cancel Sign-up': {'en': 'Cancel Sign-up', 'fr': "Annuler l'inscription"},
    'You are signed up': {'en': 'You are signed up', 'fr': 'Vous êtes inscrit'},
    'Manage Zones': {'en': 'Manage Zones', 'fr': 'Gérer les zones'},
    'Mark as Completed': {'en': 'Mark as Completed', 'fr': 'Marquer comme terminé'},
    'Volunteers': {'en': 'Volunteers', 'fr': 'Bénévoles'},
    'No volunteers yet.': {'en': 'No volunteers yet.', 'fr': 'Aucun bénévole pour le moment.'},
    'Zones': {'en': 'Zones', 'fr': 'Zones'},
    'Description': {'en': 'Description', 'fr': 'Description'},
    'Event is full or closed.': {'en': 'Event is full or closed.', 'fr': "L'événement est complet ou clôturé."},
    'Log in to join and earn points.': {
        'en': 'Log in to join and earn points.',
        'fr': 'Connectez-vous pour participer et gagner des points.'
    },
    'Are you sure you want to mark this event as completed?': {
        'en': 'Are you sure you want to mark this event as completed?',
        'fr': 'Êtes-vous sûr de vouloir marquer cet événement comme terminé ?'
    },

    # Create event
    'Organise a community clean-up': {'en': 'Organise a community clean-up', 'fr': 'Organisez un nettoyage communautaire'},
    'Event Title': {'en': 'Event Title', 'fr': "Titre de l'événement"},
    'Location / Meeting Point': {'en': 'Location / Meeting Point', 'fr': 'Lieu / Point de rendez-vous'},
    'Primary Waste Type': {'en': 'Primary Waste Type', 'fr': 'Type de déchets principal'},
    'Max Volunteers': {'en': 'Max Volunteers', 'fr': 'Nombre max de bénévoles'},
    'e.g. Downtown River Cleanup': {'en': 'e.g. Downtown River Cleanup', 'fr': 'ex. Nettoyage des berges du centre-ville'},
    'e.g. Central Park - North Entrance': {'en': 'e.g. Central Park - North Entrance', 'fr': 'ex. Parc central - Entrée Nord'},

    # Zones
    'Zone Name': {'en': 'Zone Name', 'fr': 'Nom de la zone'},
    'Short Description': {'en': 'Short Description', 'fr': 'Courte description'},
    'Add Zone': {'en': 'Add Zone', 'fr': 'Ajouter une zone'},
    'Update Status': {'en': 'Update Status', 'fr': 'Mettre à jour'},
    'Notes (optional)': {'en': 'Notes (optional)', 'fr': 'Notes (optionnel)'},
    'No zones yet.': {
        'en': 'No zones yet. Add zones to track progress.',
        'fr': 'Aucune zone pour le moment. Ajoutez des zones pour suivre les progrès.'
    },
    'cleared by': {'en': 'cleared by', 'fr': 'nettoyée par'},
    'e.g. Riverbank A': {'en': 'e.g. Riverbank A', 'fr': 'ex. Berge secteur A'},
    'Optional': {'en': 'Optional', 'fr': 'Optionnel'},

    # Leaderboard
    'Volunteer Leaderboard': {'en': 'Volunteer Leaderboard', 'fr': 'Classement des bénévoles'},
    'Rank': {'en': 'Rank', 'fr': 'Rang'},
    'How to earn points': {'en': 'How to earn points', 'fr': 'Comment gagner des points'},
    'Sign up for an event': {'en': 'Sign up for an event', 'fr': "S'inscrire à un événement"},
    'Mark a zone as cleared': {'en': 'Mark a zone as cleared', 'fr': 'Marquer une zone comme nettoyée'},
    'Bonus when event is completed': {'en': 'Bonus when event is completed', 'fr': "Bonus lorsque l'événement est terminé"},
    'Top contributors by impact points': {
        'en': 'Top contributors by impact points',
        'fr': 'Meilleurs contributeurs par points d’impact'
    },
    'Every zone cleared = real impact on your community streets.': {
        'en': 'Every zone cleared = real impact on your community streets.',
        'fr': 'Chaque zone nettoyée = un impact réel sur les rues de votre communauté.'
    },
    'No volunteers ranked yet.': {
        'en': 'No volunteers ranked yet. Sign up and clear zones to appear here!',
        'fr': 'Aucun bénévole classé pour le moment. Inscrivez-vous et nettoyez des zones pour apparaître ici !'
    },

    # Footer
    'footer_tagline': {
        'en': 'Community clean-up organiser & waste-collection scheduler',
        'fr': 'Organisateur de nettoyages communautaires et planificateur de collecte de déchets'
    },
    'footer_bootcamp': {
        'en': 'Future Coders Bootcamp 2026 Capstone · Built with Flask',
        'fr': 'Future Coders Bootcamp 2026 Capstone · Créé avec Flask'
    },

    # Flash messages & dynamic alerts
    'Account created successfully! Please log in.': {
        'en': 'Account created successfully! Please log in.',
        'fr': 'Compte créé avec succès ! Veuillez vous connecter.'
    },
    'Invalid email or password.': {
        'en': 'Invalid email or password.',
        'fr': 'E-mail ou mot de passe incorrect.'
    },
    'You have been logged out.': {
        'en': 'You have been logged out.',
        'fr': 'Vous avez été déconnecté.'
    },
    'Only organisers can create events.': {
        'en': 'Only organisers can create events.',
        'fr': 'Seuls les organisateurs peuvent créer des événements.'
    },
    'Cleanup event created successfully!': {
        'en': 'Cleanup event created successfully!',
        'fr': 'Événement de nettoyage créé avec succès !'
    },
    'This event is no longer open for sign-ups.': {
        'en': 'This event is no longer open for sign-ups.',
        'fr': "Cet événement n'est plus ouvert aux inscriptions."
    },
    'Sorry, this event is full.': {
        'en': 'Sorry, this event is full.',
        'fr': 'Désolé, cet événement est complet.'
    },
    'You are already signed up for this event.': {
        'en': 'You are already signed up for this event.',
        'fr': 'Vous êtes déjà inscrit à cet événement.'
    },
    'You have successfully signed up!': {
        'en': 'You have successfully signed up!',
        'fr': 'Vous vous êtes inscrit avec succès !'
    },
    'Your signup has been cancelled.': {
        'en': 'Your signup has been cancelled.',
        'fr': 'Votre inscription a été annulée.'
    },
    'Zone added successfully.': {
        'en': 'Zone added successfully.',
        'fr': 'Zone ajoutée avec succès.'
    },
    'Zone updated successfully.': {
        'en': 'Zone updated successfully.',
        'fr': 'Zone mise à jour avec succès.'
    },
    'Event marked as completed. Volunteers earned bonus points!': {
        'en': 'Event marked as completed. Volunteers earned bonus points!',
        'fr': 'Événement marqué comme terminé. Les bénévoles ont gagné des points bonus !'
    },
    'Username already taken. Please choose another.': {
        'en': 'Username already taken. Please choose another.',
        'fr': "Ce nom d'utilisateur est déjà pris. Veuillez en choisir un autre."
    },
    'Email already registered.': {
        'en': 'Email already registered.',
        'fr': 'Cette adresse e-mail est déjà enregistrée.'
    },
}


def t(key, lang='en'):
    """Translate a key. Falls back to English, then to the key itself."""
    if key is None:
        return ''
    key_str = str(key).strip()
    entry = TRANSLATIONS.get(key_str)
    if not entry:
        entry = TRANSLATIONS.get(key)
    if not entry:
        return key
    return entry.get(lang) or entry.get('en') or key

