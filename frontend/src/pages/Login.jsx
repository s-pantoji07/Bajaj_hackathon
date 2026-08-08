import { useState } from "react";
import { useNavigate } from "react-router-dom";

import { useAuth } from "../context/AuthContext";

const Login = () => {
  const navigate = useNavigate();

  const { login } = useAuth();

  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");

  const [error, setError] = useState("");
  const [loading, setLoading] = useState(false);

  const handleSubmit = async (event) => {
    event.preventDefault();

    setError("");

    if (!email || !password) {
      setError("Please enter your email and password.");
      return;
    }

    try {
      setLoading(true);

      await login(email, password);

      navigate("/dashboard");
    } catch (error) {
      console.error(error);

      const message =
        error.response?.data?.detail ||
        "Unable to login. Please check your credentials.";

      setError(message);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="min-h-screen bg-slate-950 flex items-center justify-center px-4">

      <div className="w-full max-w-md">

        {/* Logo / Brand */}
        <div className="text-center mb-8">

          <div className="inline-flex items-center justify-center w-14 h-14 rounded-2xl bg-orange-500 mb-5">
            <span className="text-white font-bold text-2xl">
              B
            </span>
          </div>

          <h1 className="text-3xl font-bold text-white">
            Bajaj Finserv
          </h1>

          <p className="text-slate-400 mt-2">
            Your intelligent financial assistant
          </p>

        </div>

        {/* Login Card */}
        <div className="bg-white rounded-2xl shadow-2xl p-8">

          <div className="mb-7">

            <h2 className="text-2xl font-bold text-slate-900">
              Welcome back
            </h2>

            <p className="text-sm text-slate-500 mt-1">
              Sign in to continue to your financial assistant.
            </p>

          </div>

          {/* Error */}
          {error && (
            <div className="mb-5 rounded-lg bg-red-50 border border-red-200 px-4 py-3">
              <p className="text-sm text-red-600">
                {error}
              </p>
            </div>
          )}

          <form
            onSubmit={handleSubmit}
            className="space-y-5"
          >

            {/* Email */}
            <div>

              <label
                htmlFor="email"
                className="block text-sm font-medium text-slate-700 mb-2"
              >
                Email address
              </label>

              <input
                id="email"
                type="email"
                value={email}
                onChange={(event) =>
                  setEmail(event.target.value)
                }
                placeholder="you@example.com"
                className="w-full px-4 py-3 rounded-xl border border-slate-200
                           bg-slate-50 text-slate-900
                           outline-none transition
                           focus:border-orange-500 focus:ring-2 focus:ring-orange-100"
              />

            </div>

            {/* Password */}
            <div>

              <div className="flex items-center justify-between mb-2">

                <label
                  htmlFor="password"
                  className="text-sm font-medium text-slate-700"
                >
                  Password
                </label>

                <button
                  type="button"
                  className="text-xs font-medium text-orange-600 hover:text-orange-700"
                >
                  Forgot password?
                </button>

              </div>

              <input
                id="password"
                type="password"
                value={password}
                onChange={(event) =>
                  setPassword(event.target.value)
                }
                placeholder="••••••••"
                className="w-full px-4 py-3 rounded-xl border border-slate-200
                           bg-slate-50 text-slate-900
                           outline-none transition
                           focus:border-orange-500 focus:ring-2 focus:ring-orange-100"
              />

            </div>

            {/* Login button */}
            <button
              type="submit"
              disabled={loading}
              className="w-full py-3.5 rounded-xl
                         bg-orange-500 hover:bg-orange-600
                         disabled:bg-orange-300
                         text-white font-semibold
                         transition duration-200
                         shadow-lg shadow-orange-500/20"
            >

              {loading ? "Signing in..." : "Sign in"}

            </button>

          </form>

          {/* Register */}
          <div className="mt-7 text-center">

            <p className="text-sm text-slate-500">
              Don't have an account?{" "}

              <button
                onClick={() => navigate("/register")}
                className="font-semibold text-orange-600 hover:text-orange-700"
              >
                Create account
              </button>

            </p>

          </div>

        </div>

        {/* Footer */}
        <p className="text-center text-xs text-slate-500 mt-6">
          Secure access to your personalized financial assistant
        </p>

      </div>

    </div>
  );
};

export default Login;